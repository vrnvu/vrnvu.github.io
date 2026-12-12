---
title: "what does nothing mean?"
date: 2026-12-12T00:00:00+01:00
notes: ["trust", "language"]
draft: true
---

The agent found nothing.

Did it look?

Say I’m about to merge a pull request. I asked an agent to review it half an hour ago. There are no comments.

I push another commit.

Which version did it review?

## An empty list

Take a job that reads support tickets and suggests changes to the docs. I’m interested in one ticket in particular. A customer followed our instructions for setting up SSO and got stuck halfway through.

I open the list of suggested changes. Empty.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 185" width="100%" role="img" aria-labelledby="agent-result-title agent-result-desc">
  <title id="agent-result-title">Three possible reasons a result can be missing</title>
  <desc id="agent-result-desc">Check settings if the source was outside the job’s scope. Check progress if the job is still waiting. If the job finished without a finding, see what it checked.</desc>
  <g fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.25" stroke-opacity=".48">
    <rect x="128" y="6" width="224" height="37" rx="6"/>
    <path d="M240 43V65M83 84V65H397V84M240 65V84" fill="none"/>
    <rect x="8" y="84" width="150" height="91" rx="6"/>
    <rect x="165" y="84" width="150" height="91" rx="6"/>
    <rect x="322" y="84" width="150" height="91" rx="6"/>
  </g>
  <g fill="currentColor" text-anchor="middle" font-size="17">
    <text x="240" y="30" font-weight="600">No result visible</text>
    <text x="83" y="118" font-weight="600">Outside scope</text>
    <text x="83" y="149">Check settings</text>
    <text x="240" y="118" font-weight="600">Waiting to run</text>
    <text x="240" y="149">Check progress</text>
    <text x="397" y="118" font-weight="600">Nothing found</text>
    <text x="397" y="149">Inspect the run</text>
  </g>
</svg>
</figure>

If the ticket came from a channel we excluded, I can change the settings. If it’s queued, I’ll wait. If the agent read it and found nothing, I’d like to have a look myself.

One small detail. I can open the ticket in the product and still have no idea whether the agent read it. The import finished. The review runs separately.

I’d happily trade a green checkmark on the connector for a link to the run that read my ticket.

## What did I expect to see?

I like the question behind [Absence of Evidence Is Evidence of Absence](https://www.lesswrong.com/posts/mnS2WYLCGJP2kQkRn/absence-of-evidence-is-evidence-of-absence). If something were wrong, how likely was I to find out?

Suppose the instructions really are out of date. Our agent checks links. Every link on the page works. The button the customer needs moved to a different menu six months ago.

I can account for every ticket, every page and every run. I still have very little reason to believe the instructions work.

There are two things I’d like to know about a check. Did it run on the thing I care about? Could it have caught the mistake I’m worried about?

I have [the same problem with test coverage](/writing/snapshots/).

## Leave a receipt

[Anthropic’s example of a daily brief](https://claude.dev/blog/building-effective-agent-automations/) has a particularly nasty failure mode. If one source is unavailable, the brief can look like a quiet morning. I’d want the brief to name the missing source and pick up where it left off the next time it can read it.

For a [code review](https://support.claude.com/en/articles/14233555-set-up-code-review-for-claude-code), a comment on the offending line is a pretty good indication that the reviewer got there. A clean review leaves no such trace.

So leave one.

> Reviewed `a31f208`. No findings.

I’m on `b721ca4`. That was worth knowing.
