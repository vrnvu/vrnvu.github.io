---
title: "honest errors"
date: 2026-10-27T00:00:00+00:00
notes: ["trust"]
draft: true
---

I threw a `NonRetryableError` and [Cloudflare Workflows](https://developers.cloudflare.com/workflows/) retried it.

The token had been revoked. I could keep asking for page four all day.

I sync content one page at a time. Each fetch is a step. If the server goes down, I want the step to retry. If the token is gone, I need somebody to reconnect the account.

Inside the step I knew which was which. Outside it, all I had left was the error’s `name` and `message`.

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

I’d renamed the error to preserve the status. The engine used the name to decide whether to retry. By the time the retries ran out, all the admin saw was “The sync failed unexpectedly.”

I moved the decision inside the step, while I still had the status.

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

The status still gets lost on the way out. By then I’ve already recorded why the sync failed, and the engine gets the name it expects.

I call an error honest when it keeps what it knows and gives the caller something to match on.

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

A typo in the request now looks like an outage, and the caller retries something that will never work. My "The sync failed unexpectedly" is the same handler with friendlier wording. If the detail can't go to the caller, it can at least go in the logs under a request ID they can send you.

Here’s what I’d like to get back when I hit a rate limit.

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

The caller gets `429` and `Retry-After`. I get a [message](https://www.rfc-editor.org/rfc/rfc9457) I can read and a request ID I can look up.

I can change every word of that message without changing whether the caller retries.
