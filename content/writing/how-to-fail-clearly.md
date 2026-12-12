---
title: "how to fail clearly"
date: 2026-10-28T00:00:00+00:00
notes: ["design"]
draft: true
---

Is it me? What am I doing wrong?

I get that feeling when I'm stuck in a video game. I don't know where to go next or how to get past a puzzle. Why should a product feel that way? It's a tool. It should help me get something done and make me feel good about doing it.

Support asked me why a customer's ticket import had failed. This is what the customer saw.

<table>
  <thead><tr><th>Source</th><th>Status</th></tr></thead>
  <tbody>
    <tr><td>Support inbox</td><td><span class="status status--red">Failed</span></td></tr>
  </tbody>
</table>

Hovering the badge showed "Unexpected error".

I went through the logs. The token had been revoked. Only the customer could reconnect the inbox. We made them ask support, who had to ask me, so I could tell them to reconnect it. What a waste of time for everybody.

I call this an expected error. Something is missing somewhere. Maybe I left a setting blank. Maybe the connection lost access after I set it up. My first job is to make it impossible to get into that state wherever I can. Let me pick an inbox I have access to. I can't mistype a name I never have to type. That's how I think about making illegal states unrepresentable in a UI. Don Norman writes about this in [The Design of Everyday Things](https://jnd.org/books/the-design-of-everyday-things-revised-and-expanded-edition/).

Once an error happens, make it friendly. Like Elm's [compiler errors for humans](https://elm-lang.org/news/compiler-errors-for-humans). Elm shows me where I got stuck and gives me a hint. I know why the import stopped, so I can go a step further. “Reconnect your support inbox to resume imports.” Put the button right there.

Then there are real errors. Something in my code doesn't fit the rest of the puzzle. I missed a constraint or broke an invariant. If I can't trust the worker's state anymore, crash the process. That's it. If the job is safe to retry, let it hit a fresh instance. I still have a bug to fix. This is the distinction I like in [The Error Model](https://joeduffyblog.com/2016/02/07/the-error-model/), and BurntSushi makes the case for it in [Using unwrap() in Rust is Okay](https://burntsushi.net/unwrap/).

And then the provider freaking fails. Oh no. It's somebody else's service and I can't fix it. Maybe I can keep showing the tickets we already imported. If I need their API to get new ones, I have to wait and pray. The screen can say we're waiting on the provider and we'll try again. The customer can go do something else.

We shipped a different status for each of those cases.

<table>
  <thead><tr><th>Source</th><th>Status</th></tr></thead>
  <tbody>
    <tr><td>Issue tracker</td><td><span class="status status--green">Synced</span></td></tr>
    <tr><td>Support inbox</td><td><span class="status status--red">Token rejected</span></td></tr>
    <tr><td>Help desk</td><td><span class="status status--red">Settings invalid</span></td></tr>
    <tr><td>Ticket queue</td><td><span class="status status--yellow">Source unavailable</span></td></tr>
    <tr><td>Live chat</td><td><span class="status status--yellow">Rate limited</span></td></tr>
    <tr><td>Project tracker</td><td><span class="status status--gray">Sync error</span></td></tr>
  </tbody>
</table>

Under the old system, one rate limit left a source marked “Failed” for a day. Now we retry it ourselves. I'd still give the red badge a button. “Token rejected” tells me more, but I'd still be looking for where to go next.
