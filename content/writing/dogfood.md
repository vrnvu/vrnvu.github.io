---
title: "dogfood"
date: 2026-10-27T00:00:00+00:00
notes: ["trust"]
draft: true
---

In August I found three pages in my notes that stopped mid-word. I put a warning on each one and moved on.

This is the log entry from that day, trimmed:

```markdown
## 2026-08-24 · meta

Restructured these notes. `wip/` had become a firehose: 33 pages
mixing durable explainers with dated standup snapshots, ordered
by accident.

Five groups now, split by what kind of note it is rather than
what it's about: projects/, reference/, recipes/, log/, archive/.

Three pages turned out to have been truncated when they were
originally captured, breaking off mid-word. Each carries a
warning callout now.
```

These are my work notes, the [dev log](/writing/dev-log/) I wrote about last year. They moved out of Apple Notes into a Git repo of markdown, and I publish them with [GitBook](https://gitbook.com/docs/docs-as-code/git-sync). I work at GitBook.

Each of the five groups answers one question:

- projects: am I working on this now?
- reference: how does this work, and why is it this way?
- recipes: what do I run?
- log: is this a record of a day?
- archive: is it finished or parked?

The log is one page per month, newest day on top. I write an entry once and don't edit it later. Anything worth rereading gets rewritten into one of the other groups.

The warnings lasted a week. On August 31 I deleted 25 pages in one commit, two of the broken ones among them, and rewrote the third. Then I added a rule to the repo's `AGENTS.md`:

> A warning callout telling the reader the page is unreliable is not a fix, and it never gets revisited.

The warning was me admitting the page should go, and leaving it there anyway.

That file exists because I'm not the only one reading these notes. I have a skill that searches them at the start of a session, so the agent can pick up earlier decisions. After a PR merges, Claude writes up what changed as a dated entry. GitBook Agent checks drafts against my style guide before I publish.

An agent reads every page cold, every session. It has no way of knowing which pages I've stopped believing. So the test in that file is about the cold reader: would someone landing on this page act on what it says? If they would act wrongly, the page goes.
