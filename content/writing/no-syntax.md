---
title: "no syntax"
date: 2026-09-05T00:00:00+00:00
draft: true
notes: ["attention", "language", "design"]
---

I don't use syntax highlighting. I find color themes distracting.

Error Lens stays on. Errors appear inline in red, lint and warnings in yellow. Git marks changes in the gutter. Against plain code, I see them immediately.

Reading a function and noticing a warning are different things I ask of the same interface. I want to follow the code and still see what the editor is telling me. The warning needs to reach me during the reading, without becoming something I have to go looking for.

Color is one of the editor's visual channels. I reserve it for diagnostics and changes. The source already has names, indentation, punctuation, structure. Syntax highlighting marks categories in that source. I prefer to give diagnostics and changes the visual emphasis.

{{< editor-example >}}

## Visual language

An inline diagnostic and a Git marker can refer to the same line and tell me different things. One concerns the code as it is now. The other concerns its difference from an earlier state. A change can be exactly what I intended. I still want to see where it is.

Their position carries meaning too. The diagnostic sits beside the code it concerns. The marker sits in the gutter. I can keep reading with both in view. Color and position work together; the visual language belongs to the whole arrangement.

That arrangement lets me separate two questions. Where is something worth noticing? What does it mean? I can see yellow before I read the diagnostic. The color gives me somewhere to look. The message gives me something to consider.

While the code changes, I want the interface's signals to keep their meaning. The contents of a file can be unfamiliar; I still want to know what the editor means by the signals around it. That consistency is an invariant I want from the interface. Keeping source categories out of the color channel is a separate restriction.

The code can take time to understand. I want the surrounding interface to remain understandable while I am working through it. The same applies to changes: I can know where I edited something before I have decided whether the edit was useful. Giving that information a consistent place keeps it available while I decide.

## Choose constraints

[Design is choice](/writing/user-experience-tool/). Deciding what gets emphasis is part of designing the tool I work inside. It affects what I notice while solving a problem, before I have decided what to do about it.

I choose constraints for what they make possible.

I want my development loop to [work offline](/writing/offline/). Turning Wi-Fi off exposes dependencies that are easy to overlook while the network is available. The build downloads something. A test needs a service. Documentation disappears. Each failure gives me somewhere specific to investigate.

The requirement is useful before I know the solution. I can find that the test needs a network connection without yet knowing where to separate it. The failure gives me a smaller design problem: what does this operation need, and why does the rest of the loop depend on it?

Requiring offline operation pushes me to separate what needs the network from what should run locally. Once the loop works, I can build, test, and run independently. I can iterate without waiting on someone else's uptime. I have a concrete way to check whether a change has preserved that independence: disconnect again.

In the editor, the question is smaller and the answer comes from using it. With the source plain, the diagnostics and changes are immediately visible to me. That is the consequence I want from the restriction.

## Work in progress

[Jujutsu](/writing/jujutsu-techniques/) changes another condition: how expensive it is to change my mind.

During the Spring Boot upgrade I wrote about, I could try changes before knowing how the whole sequence would fit together. I could separate them, share them, rearrange them, or undo them. The shape of the work emerged while I was doing it.

Cheap reversibility lets me use an attempt to learn something. I can try things before I fully understand them because the environment gives me a manageable way back. More of the problem becomes available to investigate through the work itself.

That raises another question about feedback. A diagnostic can be accurate while the code is deliberately unfinished. A warning can be worth knowing about while I am still deciding what the surrounding code should do. Giving it visual emphasis does not settle what I should do next.

I want to notice a diagnostic and still decide how to proceed. Its presence is useful information about the current attempt. I may need to fix the code, continue the edit, or reconsider the approach. The message should be legible while I make that judgment.

I want room to work before everything is resolved, and feedback that helps me understand the state I am working in. Reversibility makes it easier to attempt a change. Visible diagnostics help me inspect it. I want both to work while the program is still incomplete and I am still thinking.

These choices affect what I can do while I am uncertain. An independent loop gives me a way to check an idea. A reversible change gives me something I can afford to try. The editor keeps feedback beside the work, where I can use it while deciding what happens next.

In my editor, the code stays plain. Errors and warnings appear beside it, and changes stay visible in the gutter. I can keep reading and see what the tools have to tell me.
