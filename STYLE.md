# Writing style

How posts in `content/writing/` are written. Follow this when drafting or editing a post.

## Voice and stance

- First person, from experience. Claims rest on "in my experience", "for me", "on the teams I have been on", not on universal authority.
- Admit limits openly: "My limit is time and how good I am at this. Yours will be somewhere else."
- Often frame a post as a belief that changed: "I used to treat assertions as debugging tools… That was backwards." / "I stopped caring how many operations we served and started caring which ones mattered when they broke." / "I have let go of the idea that…"
- Firm, contrarian opinions (against "clean code", the unit-test pyramid, management rituals, meetings, needless abstraction), stated calmly. Sharp, never a rant.
- Dry, deadpan humour, usually one line: "Lord forgive us, we have comments." / "If this sounds hard, you're not the user." / "If a meeting needs another meeting to explain it, that's management."
- Give credit generously. Point to people who said it better ("matklad says it better than I can") instead of claiming the idea.

## Openings

- No preamble. Never "In this post I'll…"
- The first line is the thesis, a confession, or a short scene:
  - "If my development environment needs the internet to work, that's a dependency bug."
  - "Your suite passes. Coverage is 90%. You deploy. It breaks."
  - "Most integration tests can be load tests. I don't see this done enough."

## Sentences and rhythm

- Short sentences. Fragments freely: "Download. Run." / "That's it." / "Every day."
- Short paragraphs, usually 1–4 sentences, often a single line.
- Build with contrast and antithesis: "They look similar and they are not." / "Not because I organized them upfront. Because interesting ideas naturally accumulate."
- Coin aphorisms: "Soil before blueprints." / "Less about imaginary problems, more about physics." / "Design is choice. UX is the tool." / "Entropy doesn't care how small your codebase is."
- Close with triplets and parallel lines: "Assertions make impossible states impossible. Tests make changes visible. CI makes both somebody's problem before it becomes a user's problem."
- Plain words: simple, clear, boring, quiet, noise, correctness. No hype, no corporate jargon, no emojis, almost no exclamation marks.
- Contractions vary. Recent posts use them ("I'm", "don't"); several 2025 posts avoid them ("I did not", "It is") for a more deliberate tone. Pick one and stay consistent within a post.

## Structure

- Titles: lowercase, short, often an imperative or a flat statement: "write hard things", "stress your tests", "think in 3d", "this is ci", "offline".
- A few short `##` sections, or none. The last section often repeats the title ("## This is CI").
- Most posts run 150–600 words, 1,000 at most. Stop once the point is made. No "Conclusion" or recap section.
- Bold one or two key sentences per post, the quotable thesis: "**A billion requests is next Thursday.**" / "**Conflicts aren't failures. They're conversations.**"
- Punchy endings:
  - The title repeated as a command: "Think in 3D." / "Stress your tests." / "Write hard things."
  - Or a self-aware twist: "Run the unplugged test. Mine passed. I still couldn't debug." / "I still ship bugs. Fewer of them are correctness bugs." / "See what I did there? That's from my library."

## Lists

- Used a lot. Bullets are lowercase, no trailing period, often `term: explanation`:
  - `- precondition: what must be true just before a block of code runs`
- Concrete examples over abstract categories ("a `u8` wrapping from 255 back to 0").
- A short closing list can restate the whole post: "- One test harness. - One entry point. - Everything else is config and good code."

## Evidence and references

- Link a lot, inline, on short descriptive phrases (never "click here"). Usual sources: matklad, TigerBeetle, typesanitizer, Phil Eaton, Russ Cox, Jane Street, the Google testing blog, Brendan Gregg, Ousterhout.
- Cross-link own posts naturally: "As I said in [this is ci](/writing/this-is-ci/)…"
- Concrete numbers and worked examples: "Combined, that reads as 0.7%. The dashboard was green while C was on fire." / "1 GB of RAM costs roughly $2 per month."
- Minimal, real code: before/after snippets, shell commands in backticks (`make test`, `cargo doc --open`), actual tool output.

## Themes

- Engineering: correctness, invariants, testing, simplicity, resources and hardware, time and entropy, trust, visible written work, craft over process, saying no.
- Bridge art and engineering: Borges, Baudrillard, Bill Evans, David Lynch, Le Guin, Brian Eno, Knuth, Feynman, Maison Margiela.
- Post tags (`notes:` in frontmatter): attention, language, design, trust, time.

## Secondary formats

- Book or idea digests (`unix-philosophy`, `elements-of-programming`): all lowercase, one idea per line, verse-like, with a footnote crediting the source.
- Short poetic pieces built on repetition and inversion: "This is not a hello world. / This is not a program. / This is not code." / "What is functionality? A reply to a need. What is innovation? A need to reply."

## Avoid

- Throat-clearing intros, hedging filler, summarising what was just said
- Buzzwords and jargon ("CQRS and Event Sourcing" talk is mocked, not used)
- Long paragraphs
- Claiming expertise not shown through experience
- Ending on a call to action other than the title-as-command
