---
title: "how to make action clear"
date: 2026-11-23T00:00:00+00:00
notes: ["design", "attention"]
draft: true
---

A ticket is missing from my table.

Maybe I filtered it out. Maybe the connector never imported it. Maybe the import is still running.

Clearing the filter takes a second. It won’t help if the ticket never made it in.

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

I can make a hundred tickets disappear by picking a channel from a list. I can make the same hundred tickets disappear for everybody by picking a channel from a slightly different list.

I’d like to know which list I’m looking at.

## Where does this apply?

When I filter a table, I change what I see. Save that filter in my personal view and it’ll still be there tomorrow. Remove a channel from the connector and the next import skips it for the whole workspace.

Same channel picker. Three different promises.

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

[Apple’s advice on settings](https://developer.apple.com/design/human-interface-guidelines/settings) gives me a useful starting point. Keep the controls I need for the task close to the work. I shouldn’t have to leave a table to filter it.

## How did I get here?

If I’m setting up a new connector, how I find it depends on what I know. If I want Linear, give me search. If I’m looking for a meeting tool, give me a category. If I’m writing a project update, show me that I can bring meeting notes and open tickets into the same place.

Once I’ve found the connector I rarely want to see the catalog again. I want to go from a ticket to the import that brought it in. If a background job used the ticket to suggest an edit to the docs, I want a link to the edit. Reviewing the edit, I want to follow that same link backwards.

That’s what I mean by the surface of a product. From this ticket, what can I see? What can I do?

## Where do I act?

Color helps me spot a failed import. Grouping by channel tells me whether all the failures came from the same place. If the connection expired, let me reconnect it right there.

Then take me back to my table. Keep the filters. Keep the grouping. I had a reason for picking them.

I’m still looking for a ticket.
