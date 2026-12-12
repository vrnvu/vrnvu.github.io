---
title: "honest errors"
date: 2026-10-27T00:00:00+00:00
notes: ["trust"]
draft: true
---

I came across an issue with [Cloudflare Workflows](https://developers.cloudflare.com/workflows/) that reminded me of a nice metaphor.

> honesty: telling the truth and leaving nothing out
>
> synonyms: truthfulness, candor, transparency

In my workflow I sync content from multiple pages, a page at a time. Each fetch is a step. A step that throws gets retried unless it throws an explicit `NonRetryableError`.

The issue here is that an error that leaves a step keeps its `name` and `message` and loses everything else, the status code included. Why? Who knows. Errors are complex and there are multiple common protocols for them. Losing structured data and overriding it with strings is a big mistake.

A revoked token and a server outage:

```ts
// inside the step
{ name: "HTTPError", status: 401, message: "GET /pages?page=4 failed" }
{ name: "HTTPError", status: 503, message: "GET /pages?page=4 failed" }

// after the step
{ name: "HTTPError", message: "GET /pages?page=4 failed" }
{ name: "HTTPError", message: "GET /pages?page=4 failed" }
```

I wanted the status to survive, so my HTTP clients passed the status text as the second argument:

```ts
throw new NonRetryableError(message, "Unauthorized");
```

That argument is the error's [`name`](https://github.com/cloudflare/workerd/blob/97a08ceb00697ecb770bb4a7010a51df0bbb4a7a/src/cloudflare/internal/workflows-api.ts#L8), and it defaults to `"NonRetryableError"`. Wrangler's [local engine](https://github.com/cloudflare/workers-sdk/blob/ec6edddadd8395b4991b23c5300ea68b701ce720/packages/workflows-shared/src/engine.ts#L1769) decides retries with this check, and production behaved the same:

```ts
if (err.name === "NonRetryableError" ||
    err.message.startsWith("NonRetryableError"))
```

So I threw a `NonRetryableError`, and the engine retried the revoked token the same way it retries the outage.

TODO --- manually rewrote untill here, we dont want to mention github, intercom, zendesk or such, these came out of nowehre, readers woudlnt understand what the fuck is going on

Errors from the GitHub, Intercom and Zendesk SDKs were worse off, because they carried no status in their name at all. After the retries ran out they fell through to my fallback, which told the admin "The sync failed unexpectedly."

Losing information on the way up is the most common mistake we make with errors. I call an error honest when it keeps what it knows, gives the caller something to match on, and lets each layer add context without hiding what's underneath.

The easiest place to lose the status is a `fetch` wrapper:

```ts
const response = await fetch(url);
if (!response.ok) {
  throw new Error("request failed");
}
```

A 401 isn't [exceptional](https://ericlippert.com/2008/09/10/vexing-exceptions/). It's already an error, with a status and a body, and `fetch` hands you both. Throwing a plain `Error` here makes a second one that keeps only a string.

A catch-all handler drops the status too, and reports a server failure that didn't happen:

```ts
} catch {
  res.status(500).json({ error: "Something went wrong" });
}
```

A typo in the request now looks like an outage, and the caller retries something that will never work. My "The sync failed unexpectedly" is the same handler with friendlier wording. If the detail can't go to the caller, it can at least go in the logs under a request id they can send you.

HTTP already keeps the status:

```http
HTTP/1.1 429 Too Many Requests
Content-Type: application/problem+json
Retry-After: 30
X-Request-Id: 7f3c9a

{
  "type": "https://api.example.com/problems/rate-limited",
  "detail": "Too many requests for this token. Try again in 30 seconds."
}
```

`429` tells me to back off before I read the [body](https://www.rfc-editor.org/rfc/rfc9457), where a bare `400` would only say I did something wrong.

A CLI does the same with an [exit code](https://tldp.org/LDP/abs/html/exitcodes.html) and stderr, which is enough for a shell script to retry on one code and give up on the rest. In Rust the error lives in the [return type](https://joeduffyblog.com/2016/02/07/the-error-model/), and matching on the enum variant tells you which failure you got. In Go, [`%w`](https://go.dev/blog/go1.13-errors) lets each layer add context, like `fetch page 4: GET /tickets: 401 Unauthorized`, while `errors.As` still finds the original underneath.

Back in Workflows, **the one `name` field had to carry my status and the engine's retry signal, and it can't hold both.** The engine also accepts a message starting with `NonRetryableError`, so I could have moved the signal there. That's the same problem in the other field, a message written for people, which code would then have to parse.

My fix decides inside the step, while the original error still has its status:

```ts
await step.do("fetch page", async () => {
  try {
    return await fetchPage(cursor);
  } catch (error) {
    if (error instanceof HTTPError && !isTransient(error.status)) {
      await markSyncAsFailed(syncId, error);
      throw new NonRetryableError(error.message);
    }
    throw error; // transient, or not an HTTP error: let the engine retry
  }
});
```

Every connector now throws an `HTTPError` with the source's status, so a revoked token fails on the first attempt as an authentication failure, on GitHub, Intercom and Zendesk too. It's still a workaround, because any error that leaves the step still loses its status.
