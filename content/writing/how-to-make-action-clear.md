---
title: "how to make action clear"
date: 2026-11-23T00:00:00+00:00
notes: ["design"]
draft: true
---

A ticket is missing from my table.

Maybe I filtered it out. Maybe the connector never imported it. Maybe the import is still running.

Clearing the filter takes a second. It won’t help if the ticket never made it in.

A background job reads the imported tickets and suggests changes to the docs. Did it see the ticket I can’t find?

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 200" width="100%" role="img" aria-labelledby="ticket-table-title ticket-table-desc">
  <title id="ticket-table-title">Example ticket import table</title>
  <desc id="ticket-table-desc">The table can be filtered by connector or grouped by status. SSO setup was imported and links to a proposed docs edit. Invite a teammate is waiting. Export reports failed.</desc>
  <g fill="none" stroke="currentColor" stroke-width="1.25" stroke-opacity=".36">
    <rect x="5" y="5" width="430" height="190" rx="7"/>
    <rect x="16" y="15" width="159" height="28" rx="4"/>
    <rect x="184" y="15" width="147" height="28" rx="4"/>
    <path d="M159 27l4 4 4-4m148 0 4 4 4-4M5 53h430M5 88h430M5 124h430M5 159h430"/>
  </g>
  <g fill="currentColor" font-size="16">
    <text x="25" y="35">Connector: All</text>
    <text x="193" y="35">Group by: None</text>
    <g font-weight="600">
      <text x="16" y="76">Ticket</text>
      <text x="174" y="76">Import status</text>
      <text x="297" y="76">Docs</text>
    </g>
    <text x="16" y="112">SSO setup</text>
    <text x="16" y="147">Invite a teammate</text>
    <text x="16" y="182">Export reports</text>
    <circle cx="180" cy="107" r="4" style="fill: var(--nb-teal, currentColor)"/>
    <circle cx="180" cy="142" r="4" opacity=".5"/>
    <circle cx="180" cy="177" r="4" style="fill: var(--nb-brick, currentColor)"/>
    <text x="192" y="112">Imported</text>
    <text x="192" y="147">Waiting</text>
    <text x="192" y="182">Failed</text>
    <text x="297" y="112" text-decoration="underline">Proposed edit</text>
    <text x="297" y="147" opacity=".5">—</text>
    <text x="297" y="182" opacity=".5">—</text>
  </g>
</svg>
</figure>

## Where does the work go?

If I’m looking at an imported ticket, I want to see whether it led to a change in the docs. If I’m reviewing a proposed change, I want to open the tickets behind it. Where I start tells you which link I need.

## Where do I change it?

If I’m looking at a connector, I expect to find its settings there. If I’m setting up a workspace, I want one place to find and change settings across features. For a chat connector, both routes can take me to the same channel picker.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 162" width="100%" role="img" aria-labelledby="agent-settings-title agent-settings-desc">
  <title id="agent-settings-title">Two routes to the same feature setting</title>
  <desc id="agent-settings-desc">Start from a feature and open its settings, or start from global settings and find the feature. Both routes can lead to the same control.</desc>
  <g fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.25" stroke-opacity=".48">
    <rect x="17" y="6" width="208" height="63" rx="6"/>
    <rect x="255" y="6" width="208" height="63" rx="6"/>
    <path d="M121 69V90H359V69M240 90V111" fill="none"/>
    <rect x="133" y="111" width="214" height="42" rx="6"/>
  </g>
  <g fill="currentColor" text-anchor="middle" font-size="18">
    <text x="121" y="32" font-weight="600">Feature</text>
    <text x="121" y="55">Open its settings</text>
    <text x="359" y="32" font-weight="600">Global settings</text>
    <text x="359" y="55">Find the feature</text>
    <text x="240" y="138" font-weight="600">Same control</text>
  </g>
</svg>
</figure>

Where I open a setting and where it applies are two separate questions. I can open a connector from global settings and still be changing only that connector. If I’m setting a default for the whole workspace or changing who can use a source, say so.

Show me when the change takes effect, too. Filtering the table changes what I see now. Saving the view changes what I see when I come back. Changing which channels to import affects future runs. All three can look like picking a channel from a list.

If I’m setting up a new connector, how I find it depends on what I know. If I want Linear, give me search. If I’m looking for a meeting tool, give me a category. If I’m writing a project update, show me that I can bring meeting notes and open tickets into the same place.

## What can I work out from here?

Color helps me spot an import error. Filtering by connector answers a different question. Which of my sources made it in? Grouping by channel can show me whether the errors are all in one channel or spread across several.

An empty result is harder to read. Did the job leave this source out, is it still waiting, or did it check the source and find nothing? I need to know which before I decide what to do.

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

If the import failed, name the source and tell me what failed. An expired connection gives me something to fix. A job that’s still running gives me a reason to wait. If the job finished, show me what it checked.

## Where do I act?

If an import failed and I can retry it, put Retry beside the failure. Keep its status there, too. I should be able to see whether the retry ran and what it brought in.

I do the same thing with [feedback on a pull request](/writing/visibility-collaboration/). Leave a comment on the line in question. I can push a fix and ask for another look in the same thread.

Back to my missing ticket. If it’s hidden, let me clear the filter. If the import is still running, show me how far it got. If the connector skipped the channel, take me straight to the channel picker.
