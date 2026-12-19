---
title: "code readability"
description: "Readability is syntax that makes semantics obvious. Did I just move that value or copy it?"
discovery: >-
  Readable code makes its semantics obvious from its syntax. A reader should be able to
  tell whether an assignment moves or copies a value, whether a variable holds a reference
  and whether a loop mutates its inputs.

  Díaz draws on the distinction between syntax and semantics taught in Cornell’s OCaml
  course, CS 3110, to give code reviewers a test for readability that works across
  programming languages.
date: 2022-06-07T00:00:00+00:00
notes: ["language"]
aliases: ["/posts/code-readibility/", "/writing/code-readibility/"]
---
Two definitions I picked up from one of the best courses I've taken.¹

- syntax: the rules that say what counts as valid code. punctuation, keywords, structure
- semantics: what that code means. what it does, what it represents

Which gave me a definition I still use: readability is syntax that makes semantics obvious.

- not imperative versus functional
- not tabs, spaces, or where the braces go
- whether a value is being moved or copied
- whether I'm holding a reference or the thing itself
- whether a loop mutates what it touches or leaves it alone

A good language makes semantics obvious. When the language won't, I try to do it anyway.

¹ CS3110, Cornell's OCaml course.
