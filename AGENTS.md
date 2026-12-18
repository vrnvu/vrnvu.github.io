# arnaudiaz.com

Arnau Díaz's personal website and writing archive, built with Hugo.

## Editorial work

Read `STYLE.md` and these essays before editing prose. Use them as references for voice,
without imposing the same structure on every piece.

- `content/writing/offline.md` for direct technical arguments
- `content/writing/build-a-library.md` for humor and personal observations
- `content/writing/design-is-not-a-senior-privilege.md` for experience and judgment

Write for experienced engineers. Use simple American English. Keep the
first person, contractions, deliberate fragments, humor and shifts in rhythm.
Let a concrete example earn the abstraction. Trust the reader to follow it.

- Proofreading means fixing grammar, spelling, punctuation and awkward phrasing.
  Leave arguments, structure and deliberate stylistic choices alone.
- When editing for clarity, cut repetition before adding explanation.
  Let each paragraph contribute something. Stop when the argument is complete.
- For a rewrite, explain significant tradeoffs. Avoid generic openings,
  forced connections to other essays and conclusions that repeat the premise.
- Preserve public-safe notes and research verbatim. If a draft makes several
  independent arguments, consider splitting it before cutting material.
  Track unused ideas separately in `drafts/` so they can be revisited.
- Flag questionable claims separately. Never invent experiences, opinions,
  measurements, quotations or references. Preserve quoted wording and code
  when proofreading prose.

## Monthly reviews

Treat the entire repository as public, including drafts, comments and history.
Keep private research, evidence, unused alternatives and editorial questions
outside this repository. Never paste a full review here, even temporarily.

- For each requested month, save one reviewed `/now` draft in
  `drafts/monthly-review/YYYY-MM.md`. Start with `## YYYY / MM`.
- For backfills, check every month in the range. Preserve existing edits.
  Report gaps when the evidence is thin. Use only what was known at the time.
- Use personal observations and clearly hypothetical examples. Remove internal
  names, links, incidents, metrics, customer details and unreleased plans.
  If a detail might identify private work, leave it out and flag it privately.
- Keep `content/now.md` unchanged unless explicitly asked to publish an update.
  Verify that draft text stays out of generated pages and feeds.

## Publishing and development

- Keep editorial material in `drafts/` and essays in `content/writing/`.
  Preserve publication status unless explicitly asked to change it.
- Preserve URLs, aliases, front matter, links and Hugo shortcodes.
  Use lowercase titles for new essays.
- Follow existing Hugo conventions. Avoid unnecessary dependencies.
  Leave generated files in `public/` and `resources/` alone.
- Use Jujutsu (`jj`) for version control. Review `jj status` before editing
  and `jj diff` afterward.
- Run `npm run build` after site changes. Check affected links, shortcodes
  and front matter separately.

## Agent access

- Keep GitHub Pages as the host. Publish index.md alongside each HTML page,
  link it as an alternate and keep the recovery links in 404.md current.
- TODO if moving to Vercel: implement https://acceptmarkdown.com/ negotiation
  for GET and HEAD. Honor Accept weights, exclusions and wildcards. Default
  to HTML, serve text/markdown with charset=utf-8 when preferred, and return
  406 for unsupported types. Vary on Accept and preserve Accept-Encoding.
  Test both variants through the cache, including real HTTP 404 responses
  with the short Markdown recovery body. Preserve redirects and asset types.
