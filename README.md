# KDMA Decision Memory Agent

An AI agent that remembers your team's past decisions and warns you before you repeat an old mistake.

## The problem
Teams make a decision, forget why, and argue about it again 3 months later. When a person leaves, the reasons leave too.

## How Hindsight memory is used
- Retain: every decision and its result is saved in a Hindsight memory bank called decision-memory.
- Reflect: when someone asks about a new idea, Hindsight reasons over the past decisions and answers with the real history.
- Before and after: the web page asks two banks the same question. One bank is empty (no memory). One has the team history. You see the difference side by side.

## Demo
Question: "We want to rename the app next week. Any problem?"
- Without memory: "You have full flexibility."
- With memory: warns about the July rename failure and the rule to announce big changes one week early on WhatsApp.

## Run it
You need Python 3 and a Hindsight Cloud API key.

    export HINDSIGHT_API_KEY="your-key-here"
    BANK=empty-test python decision.py log "Our team is new and has no history yet."
    while read -r line; do python decision.py log "$line"; done < seed.txt
    python app.py

Then open http://localhost:8000

## Files
- app.py: small web server
- index.html: the page
- decision.py: save and ask from the command line
- seed.txt: sample team decisions
