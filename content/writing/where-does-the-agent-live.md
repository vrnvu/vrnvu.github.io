---
title: "where does the agent live?"
date: 2026-12-12T00:00:00+01:00
notes: ["design", "time"]
draft: true
---

Say I import tickets from fifty sources. Three fail.

> Show me the ones that failed and give me a button to retry them.

I can think of two very different implementations of that button. They look exactly the same.

## The cheap one

The product already knows how to retry a source. The agent filters the table, adds a link to each failed import and puts a Retry button next to it. I use it three times and throw the view away.

I like disposable software. I’m unlikely to need that particular table again. I’m quite happy to keep the operation behind the button.

For that to work I need to be able to list imports, inspect a failure and retry a source independently of whatever screen we shipped. I’d want the same operations available to a CLI. I’d probably start there.

## Who gets to press it?

I could ask the agent what failed, copy three IDs out of the conversation and paste them into the product. I’ve just implemented a pretty bad integration.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 229" width="100%" role="img" aria-labelledby="agent-surface-title agent-surface-desc">
  <title id="agent-surface-title">Agent above the human or at the same level</title>
  <desc id="agent-surface-desc">On the left the agent sits above the human, with the human connected to the product surface. On the right the human and agent sit alongside each other and both reach the same surface. A dashed extension shows the surface opening to the agent.</desc>
  <g fill="none" stroke="currentColor" stroke-width="1.25" stroke-opacity=".48">
    <rect x="8" y="36" width="220" height="183" rx="8"/>
    <rect x="252" y="36" width="220" height="183" rx="8"/>
    <path d="M118 95V115M118 153V175M310 153V175M414 153V175"/>
    <g fill="currentColor" fill-opacity=".05">
      <rect x="63" y="57" width="110" height="38" rx="5"/>
      <rect x="63" y="115" width="110" height="38" rx="5"/>
      <rect x="23" y="175" width="190" height="29" rx="4"/>
      <rect x="267" y="115" width="86" height="38" rx="5"/>
      <rect x="371" y="115" width="86" height="38" rx="5" stroke-dasharray="5 4"/>
      <path d="M362 175H267V204H362"/>
      <path d="M362 175H457V204H362" stroke-dasharray="5 4"/>
    </g>
  </g>
  <g fill="currentColor" text-anchor="middle" font-size="18">
    <text x="118" y="24" font-weight="600">Agent above the human</text>
    <text x="362" y="24" font-weight="600">Agent at the same level</text>
    <text x="118" y="82">Agent</text>
    <text x="118" y="140">Human</text>
    <text x="310" y="140">Human</text>
    <text x="414" y="140">Agent</text>
    <text x="118" y="195" font-size="16">Product surface</text>
    <text x="362" y="195" font-size="16">Shared product surface</text>
  </g>
</svg>
<figcaption>The dashed edge shows the shared surface widening to include the agent.</figcaption>
</figure>

Give the agent access to the same operations and I can ask it to prepare the retries. I can check the list before it runs them. Or I can give it permission to retry a rate-limited import on its own once the provider lets us.

Those are different amounts of [delegation](https://medium.com/@dirkjankraan/the-shift-to-agentic-ux-do-the-thinking-for-me-55b68b289de9). I’d expect to find the result in the import history either way.

Sometimes the product is the best place to start. In [Relay](https://developers.openai.com/blog/codex-as-a-platform), a sample shipment dashboard, I’ve already picked a shipment. The application can pass that context to the agent and ask me to approve a rebooking. Imagine having to describe the shipment to a chatbot sitting right next to it.

Sometimes the conversation is already happening somewhere else. I like [feedback on a pull request](/writing/visibility-collaboration/) because a teammate can come along tomorrow and see the comment, the fix and the second review. I’d give an agent a seat in that thread.

The [Runme notebook example](https://developers.openai.com/blog/automating-repetitive-work-at-openai-with-codex) takes this further. The plan, the commands and the results live together. Someone else can open the notebook and pick up the work.

## The expensive one

Back to my three failed imports. This time the only operation we have is *run the whole import again*.

The agent could put that behind my button. I’d be pretty annoyed to see the other forty-seven sources start moving.

So what would it take to actually build the operation I asked for?

Pick one of the failures. The worker wrote half the tickets before it died. Can we resume from there? If we start over, will we duplicate them? What happens if the scheduled import starts while my retry is running?

These are the questions I’d ask in a design review. Funny how quickly we got there from a filter and a button.

Suppose the agent implements the missing operation, writes the tests and opens a PR. We review it and ship it. The next time I ask for that table, the cheap implementation works.

I asked for a way to do something, and the product gained a feature while I was using it.

I’d still throw the table away.
