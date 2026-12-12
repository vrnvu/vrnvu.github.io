---
title: "how to make action clear"
date: 2026-11-23T00:00:00+00:00
notes: ["design"]
draft: true
---

Start with a table. I can add a row, edit it, or delete it. I can also filter the table or group its rows. Adding a row changes the data. Grouping the rows changes the view. Saving that grouping changes what I’ll see when I come back.

- Surface is what I can see and do with a product.
- A view shows me part of the product’s data and gives me controls to work with it. In a table, I can edit, filter, or group rows.
- Space is where a change applies. This view, a feature, or the whole workspace.
- Time is how long the change lasts. I can group rows for now or save the grouping for next time.

Say the table lists tickets we import from another app. A connector brings them in, and a background job reads them to suggest changes to the docs. If a ticket is missing from the table, I might need to clear a filter, change what the connector imports, or wait for the import to finish.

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

The same goes for feedback on a pull request. I open a PR on day one and leave notes as I go so someone else can pick up the work. If an agent reviews the PR, it can leave a comment where the team already works. I can push a fix and ask for another look in the same thread. [visibility and collaboration](/writing/visibility-collaboration/)

When I come back to the table, I want to see what changed. If there’s a failure, show me where it happened and what I can do about it.

<!-- Working notes

### Exploring generated views and new capabilities

I can ask the product to show me which sources failed to import. It could put the failures, source links, and a retry button in one view. That button can call an action the product already has.

Now suppose the product can only rerun the whole import, and I want to retry just the failed sources. The agent could add that operation and put it behind the button. I asked for a way to do something, and the product gained a feature while I was using it.

The distinction is between changing how the product presents its capabilities and changing what the product can do. An agent could generate a view for the task at hand. It could also write and install the behavior that makes a new action possible. That second change widens the product surface.

I’d build the product so I can work with its data and actions without going through a particular screen. Then the table is one way to use it. An agent can make another view for the task I’m doing. And if I ask for something the product can’t do yet, it could add the action and give me a place to use it.

### Earlier research and outline

I’d use **what the interface lets me know** for LessWrong and **where the agent enters the product** for Lobsters. If you publish one version, I’d pick the second. It sounds closer to your writing in _think in 3d_ and leaves room to talk about layers, settings, and collaboration.

- **LessWrong — _what the interface lets me know_** or _what does “no findings” mean?_ Start with a belief you want to check: “The agent read this ticket and found nothing worth changing.” What evidence does the product give you for that belief? What would make you wait, change a setting, or ask it to try again? That’s the rationality argument.
- **Lobsters — _where the agent enters the product_** or _same surface, different role_. Ask when to build an interaction into the product and when to let the agent participate through actions the product already has.

### Outline

1. **What can I do next?** Open with what the product needs to tell me about data, state, and settings.
2. **Where does the work go?** Define the product surface. Show how a feature gives me an action and where the API fits.
3. **Where do I change it?** A feature and global settings can lead to the same control. Ask which features and which people or agents it affects, and how long the change lasts. The connector catalog adds the discovery question. Am I browsing by category, by the task I want to do, or by name?
4. **What can I work out from here?** Use filtering, grouping, and the empty-result diagram. Which items were imported? Which did the job check? Follow a source to its results or a result back to its sources.
5. **Where can I act on the result?** Push an interaction into a feature or bring an agent into an existing one. Show the two agent placements and use Kraan’s scale to talk about delegation. Close on a PR. I request a review, get a comment, push a fix, and ask for another look. A teammate opens the PR the next day and can see what changed, why, and what’s left to do.

### LessWrong angle and references

Working title **what the interface lets me know**. Start with one belief I want to check. I think the agent read this ticket and found nothing worth changing. What would I expect to see if it did? What would I expect to see if it never got to the ticket?

A connector can be enabled, a ticket can be parsed, and the agent can still have yet to evaluate it. Those are different things I might know. An empty findings list could also mean the agent evaluated the ticket and came back with nothing. If it matters what I do next, the UI should help me tell those cases apart. I might change the scope, wait for the job, or ask the agent to take another look. Even a completed evaluation only tells me about what that run checked and was able to detect.

That gives the post a way to connect the rest of the outline. Settings tell me what the agent is allowed to use. Filters and links let me check what made it through and follow a source or finding. The shared issue or PR gives me somewhere to act on what I learn. I can build a native feature when I need the product to expose a state, and let the agent act as a collaborator when the actions and place for the conversation already exist.

- **What does an empty result tell me?** Yudkowsky’s point is that the strength of a missing observation depends on how likely I was to see it. Apply that to the connector example. What would the UI show if the ticket was excluded, queued, or evaluated? [Absence of Evidence Is Evidence of Absence](https://www.lesswrong.com/posts/mnS2WYLCGJP2kQkRn/absence-of-evidence-is-evidence-of-absence)
- **What did the agent actually do?** Lim, Dey, and Avrahami studied questions people ask when an intelligent system acts or fails to act as expected. Their paper connects those questions to Norman’s gulfs. W3C PROV gives me a way to describe the link between the source, the work that used it, and the resulting finding. [Why and Why Not Explanations](https://www.cs.cmu.edu/~byl/publications/lim_chi09.pdf) · [W3C PROV Model Primer](https://www.w3.org/TR/prov-primer/)
- **Where do I look or change something?** Apple’s guidelines put task-specific controls like filters in the view they affect and give general preferences a home in Settings. Shneiderman’s dynamic queries explain what an interactive filter lets a person do. Pirolli and Card give me a way to think about the catalog too. Do category names or examples of a job give me a better clue about where to look, given what I came for? [Apple’s Settings guidelines](https://developer.apple.com/design/human-interface-guidelines/settings) · [Dynamic Queries for Visual Information Seeking](https://www.cs.umd.edu/users/ben/papers/Shneiderman1994Dynamic.pdf) · [Information Foraging in Information Access Environments](https://www.chi1995.chistatic.hosting.acm.org/proceedings/papers/ppp_bdy.htm)
- **Why keep feedback with the work?** Dourish and Bellotti studied how people coordinate when they can see each other’s work in a shared editor. My PR example applies that idea to agents. The comment gives the team a record of what the agent found, and the thread gives them somewhere to respond. Appleton’s work on shared artifacts and richer agent interfaces is a more recent point of comparison. [Awareness and Coordination in Shared Workspaces](https://www.dourish.com/publications/1992/cscw92-awareness.pdf) · [Planning with Agents](https://maggieappleton.com/planning-agents)

### Agent maturity and interaction

- **Dirkjan Kraan describes how the agent shows up in the interface.** His maturity model runs from manual to assistive, advisory, collaborative, and autonomous. He also sketches agent-powered screens, conversational UI, embedded assistants, and hybrids. His examples start from the job someone is trying to do. I want to connect that to the product surface where the agent takes part and where the person can follow up. [The Shift to Agentic UX](https://medium.com/@dirkjankraan/the-shift-to-agentic-ux-do-the-thinking-for-me-55b68b289de9)

I can delegate the task and still need to reason about the result. An agent can work independently and leave its feedback where I can see it, check it, and ask for a follow-up.

### Claude examples

- **A failed read can look like a quiet run.** Anthropic’s daily brief example can report “nothing new” if a source fails. Their fix is to post what the agent could read, name the unavailable source in the same brief, and keep that source’s place so a later run can catch up. This is a concrete case for the empty-result section. [Building effective agent automations](https://claude.dev/blog/building-effective-agent-automations/)
- **Report back where the change is reviewed.** Anthropic’s team puts agent findings on the relevant lines of a pull request and resolves them in the same threads. The product also posts a confirmation when the review finishes without findings. That completion signal gives people a way to tell that the review actually ran. [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/) · [Claude Code Review documentation](https://support.claude.com/en/articles/14233555-set-up-code-review-for-claude-code)
- **The same work can have a local and a global view.** With Claude Tag, teammates can tag the agent and steer its work in a shared Slack thread. A resulting pull request can link back to that thread. Organization owners also have an Activity page to review tasks across the organization. The Slack thread helps me follow one task. The Activity page helps an owner see what’s happening across many. [Claude Tag documentation](https://support.claude.com/en/articles/15594475-what-is-claude-tag)
- **A setting has a scope and a value in use.** Claude Code distinguishes personal, project, and organization settings. Its status view shows which settings sources the current session loaded. That gives me a concrete example of the question after I change a setting. Which sessions does this reach, and how can I check that the change took effect? [Settings files and precedence](https://code.claude.com/docs/en/settings)

### OpenAI developer blog examples

- **The product can give the agent its starting point.** In Relay, a sample shipment dashboard, I select a shipment and pick an action. The product knows which shipment I’m looking at, gives the agent the relevant tools, and asks for approval before rebooking. When the record changes, the dashboard updates. This is an example of building an agent-powered action into a product surface people can already use. [Codex as a platform](https://developers.openai.com/blog/codex-as-a-platform)
- **A shared artifact can hold the decision and its history.** In the Runme example, a notebook holds the goal, the plan, the commands, and the results. A person reviews the plan, Codex does the work, and a teammate can open the notebook later to see what was tried and why a decision was made. This gives me an example of collaboration outside a PR thread. [Automating repetitive work at OpenAI with Codex](https://developers.openai.com/blog/automating-repetitive-work-at-openai-with-codex)
- **A question can arrive while the work is still running.** In the meeting briefing example, the agent asks what the meeting is about and keeps researching while it waits. The application closes the question when the answer is no longer needed. This is another kind of feedback to design for. What can I answer while the agent is working, and until when? [Time awareness and async input for personal agents](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents)

### Agent collaboration diagram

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

-->
