# No syntax: structure and editorial material

Working companion to `content/writing/no-syntax.md`. The post is deliberately a long editorial draft, with `draft: false` so it appears in normal Hugo builds. These notes preserve alternative structures and material for a later edit.

## What the post is trying to discover

Start with the actual editor and investigate what the arrangement makes possible. Plain source leaves visual emphasis for inline diagnostics and Git changes. That is a choice about attention, expressed through a visual language.

The wider subject is how Arnau designs the conditions in which he works. Offline operation exposes dependencies and gives him an independent development loop. Jujutsu makes experiments easier to undo, so an attempt can help him understand the problem. The editor makes feedback available while that attempt is still unfinished.

The essay's most useful development is that noticing a diagnostic does not settle the next action. The environment can stay understandable while the program and the author's understanding are incomplete.

Audience: experienced engineers. Let the operations and their consequences carry the argument. Terms such as constraints and invariants should identify a property the passage has already made concrete.

## Three viable structures

### 1. Editor first, then working conditions: selected

Open with no highlighting, Error Lens, and the Git gutter. Move through attention and visual meaning, then reach “Design is choice” and the wider principle. Use offline and Jujutsu to add different consequences. Return to the editor with a richer understanding of feedback.

This gives the title an immediate subject and earns the broader argument through something the reader can inspect. It also leaves room for the later complication: visible errors can coexist with intentionally unfinished work.

The main editing pressure is repetition. A paragraph about visibility needs to add something beyond the opening observation: location, interpretation, consistency, or the decision the information supports.

### 2. Constraint first, then the surprising small example

Open with “I choose constraints for what they make possible.” Establish the offline requirement and what disconnecting reveals. Bring in no syntax highlighting as a smaller decision about visual emphasis. Jujutsu then broadens the thought to capabilities and reversibility.

This would make a coherent essay about choosing a development environment. The title would probably need to broaden too: “working conditions” or “choose constraints.” It delays the new editor observation, so it is less suited to the current “no syntax” brief.

### 3. Unfinished work first

Open with “A diagnostic can be accurate while the code is deliberately unfinished.” Ask what the environment should communicate during that state. Introduce the editor arrangement, then Jujutsu's room for experimentation. Bring in offline as a condition for independently checking an attempt.

This is the strongest alternative if the author wants to develop the new feedback-and-judgment idea further. It needs a real experience of handling diagnostics during an incomplete edit to sustain a longer opening. The present draft expresses a desired way of working without inventing that anecdote.

## Selected structure, beat by beat

### Introduction: show the arrangement

Opening:

> I don't use syntax highlighting. Error Lens stays on.

Supply red inline errors, yellow lint or warnings, and Git gutter markers immediately. The experience is specific enough to establish the writer's position. Readers know what the tools do.

### Hook: name the two demands on attention

> Reading a function and noticing a warning are different things I ask of the same interface.

This is the intellectual hook. It makes the question larger than a theme preference while keeping it inside the work. Follow it into what the writer needs to read and what he needs to notice during that reading.

### First turn: visual language includes location

An inline diagnostic concerns the present code; a Git marker concerns a difference. Both can refer to the same line. Their placement is part of what they communicate.

Then separate noticing from interpreting: yellow gives somewhere to look; the diagnostic gives something to consider. A color is not the whole message.

### Second turn: stable meanings amid changing code

The intended invariant is a stable relationship between an interface signal and its meaning while the code changes. Removing source colors is a separate restriction on visual emphasis. The setting does not create the convention; it gives the retained convention more prominence in this setup.

Keep the practical consequence: an unfamiliar file can demand interpretation while the surrounding interface remains familiar. No textbook definition of an invariant is needed.

### Third turn: “Design is choice” acquires a consequence

Use the sentence after the reader has seen the choice at work. Link it to the existing UX post. Follow with:

> I choose constraints for what they make possible.

Offline makes the mechanism concrete. Disconnecting exposes a dependency before the solution is known. Requiring independence pushes a design decision; disconnecting again checks whether the property survived a later change.

Keep the editor comparison experiential. The author has observed that the feedback is immediately visible. This is a different kind of evidence from an offline build completing successfully.

### Fourth turn: Jujutsu complicates the idea

Jujutsu makes experiments cheaper to undo. The Spring Boot upgrade is a real example from the earlier post, but only a short reminder is needed. The useful consequence is that an attempt can precede complete understanding.

Then return to a diagnostic in unfinished code. Accuracy does not determine urgency or the next action. The writer wants to see the signal and retain the ability to decide how to proceed. This adds something new to “feedback.”

### Ending: return to the actual editor

The final view should now carry the earlier thought: the tools remain understandable while the work is unresolved.

Current ending:

> In my editor, the code stays plain. Errors and warnings appear beside it, and changes stay visible in the gutter. I can keep reading and see what the tools have to tell me.

The post ends with the writer working in the environment he chose. There is no need for a recommendation to configure the reader's editor.

## Hooks and endings to keep available

Alternate opening that goes straight to the intellectual problem:

> Reading a function and noticing a warning are different things I ask of the same interface. I disable syntax highlighting so I can give the feedback more visual emphasis.

Alternate opening that foregrounds intent:

> I don't use syntax highlighting. I keep color for the things I want to notice while I am reading the code.

Theory-first opening, better for the second structure:

> I choose constraints for what they make possible. Requiring my development loop to work offline gives me somewhere concrete to look when a dependency gets in the way.

Ending that emphasizes judgment:

> The diagnostic is beside the code. I can see it while I decide what to do next.

Ending that emphasizes the visual choice:

> I leave the code plain so I can see what the editor has to tell me.

Ending from the early draft, kept as a narrower option:

> I want to notice a warning while I am making the change that caused it.

This last version fits a shorter piece about immediate feedback. It narrows the longer essay's concern with uncertain and unfinished work, and assumes the relevant warning comes from the current edit.

## Idea bank for the next edit

### Readability and the editor's commentary

The earlier “code readability” post defines readability as syntax that makes semantics obvious. A possible branch could investigate what belongs in the source and what the editor adds about it.

Exploratory paragraph:

> In “code readability,” I wrote that readability is syntax that makes semantics obvious. Whether a value is moved or copied matters to me. So does what a loop mutates. Those are things I need to understand about the program. In the editor, I am also reading information about the current attempt: a diagnostic, a change, something still unresolved. Both have to fit on the screen.

The connection is promising, but the current material does not establish that turning off highlighting improves comprehension. A concrete answer about what the author gives up, retains, or reads differently would give this branch more substance.

### Feedback during incomplete edits

> A diagnostic can be accurate while the code is deliberately unfinished.

This is the strongest new line from revision. It supports the difference between making information visible and deciding what action it requires.

An actual example of leaving a diagnostic visible while finishing an edit could expand this into a substantial section. None has been supplied, so the draft stays with the author's desired relationship to feedback. Do not invent a timeline, a specific warning, or a habit of ignoring warnings.

### Constraints that reveal a question

Turning off Wi-Fi can expose a dependency before the author knows how to remove it. That makes a requirement useful during investigation, not only as a final acceptance check.

This is a richer link to Jujutsu: one reveals something to investigate; the other makes investigation by attempted changes manageable. Keep their mechanisms distinct.

### Persistent emphasis and interruptions

A gutter marker can identify a successful edit. An inline diagnostic can identify an unresolved problem. Both deserve visibility without demanding the same response.

There may be another post here about visual emphasis, interruption, and how a tool expresses priority. The current essay has enough to make the distinction without claiming a measured reduction in distraction or cognitive load.

### The site as another possible example

The repository's `hugo.toml` already selects the `bw` code-highlighting style and documents the absence of token colors. This is a verifiable echo of the editor choice in the site's presentation. The draft does not turn that implementation detail into an invented account of the author's intent. It could become a small supporting example if the author wants to connect the site and the editor explicitly.

### Visual evidence

The supplied editor screenshot shows plain source. It can establish the ordinary state near the opening. It does not show an inline error or warning, so it cannot by itself illustrate how diagnostic feedback appears in that state.

If the post later uses a second screenshot, the useful subject would be a real diagnostic and Git marker in context. No image or example has been fabricated for this draft.

## What the two review rounds changed

Three agents read the brief and a varied set of the author's posts without the conversation's earlier drafts. Their first roles were structural editing, skeptical engineering review, and voice/narrative review. All three independently favored beginning inside the editor and widening to design after the observation.

### Round one: 1,115-word exploratory draft

The draft established the configuration but kept repeating the claim that removing syntax colors made room for feedback. The sections on earlier posts felt too much like a tour of references.

Changes taken forward:

- Move the sustained-reading versus noticing problem close to the opening.
- Give position a role in the visual language.
- Distinguish stable meanings from the separate decision to remove source colors.
- Let offline operation reveal a design question before supplying a solution.
- Develop the difference between noticing feedback and deciding what to do with it.
- Let Jujutsu explain why unresolved work can still be productive.

### Round two: 1,087-word revised draft

The reviewers found distinct movement in noticing, interpretation, and judgment. They supported keeping the unfinished-code passage and the asymmetry between offline, Jujutsu, and the editor choice.

Final changes:

- Remove the textbook definition of an invariant.
- Move the undeveloped readability connection to this idea bank.
- Remove broad restatements and an unnecessary “every time” claim.
- Keep the immediate-visibility observation, which the user explicitly supplied.
- Return to the actual screen once at the end, with a less slogan-like rhythm.

The draft is still intentionally expansive. The next trim can reduce explanation after preserving the passages that add distinct thought: reading versus noticing, meaning through position, stability while code changes, constraints that expose dependencies, and feedback during unfinished work.
