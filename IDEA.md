# Idea: the night a stranger's chart sold your ETH for you

The brief is a letter to your own future self about one crypto lesson
worth remembering (the gate allows 1–500 characters). The judge
compares letters two at a time and weighs, in order: (1) it is a
letter from the writer to their own future self about a crypto lesson,
not an essay, a list of tips or a note aimed at nobody; (2) clarity —
what happened, what the lesson was, and what the writer now does
differently all come through on one reading, in plain, well-ordered
sentences; (3) originality — the lesson comes from something specific
and particular, not a stock warning about volatility or a slogan about
never investing more than you can afford to lose; (4) emotional
impact — it sounds like a real person being honest with someone they
care about; (5) craft of the letter form — an address to the future
self, the memory itself, and a closing that lands, held together as
one short piece rather than a fragment.

## Candidates

1. **(185 chars, chosen)** "Dear future me, remember the night you
   sold half your ETH at 2am because a stranger's chart scared you,
   and never again let someone else's fear decide what your own
   conviction is worth."
2. **(211 chars)** "Dear future me, the night you panic-sold your ETH
   at 2am because a stranger's red chart scared you cost you more
   than money, so from now on you sleep on every sell and only ever
   sell a plan you wrote while calm."
3. **(209 chars)** "Dear future me, you once sold your ETH at 2am
   because a stranger's chart told you to be afraid, and the loss
   taught you this: never sell a belief you bought with research just
   because someone else is shouting."
4. **(190 chars)** "Dear future me, remember the afternoon a phone
   reset nearly ate your seed phrase, and keep those words on paper
   in two places so a dead screen can never lock you out of your own
   money again."

## Why the first one won

- **(1) A real letter:** it opens "Dear future me" and stays in the
  second person throughout — the writer talking to the one person who
  will open this years later. Nothing in it reads as advice to a
  stranger.
- **(2) Clear on one reading:** what happened (sold half your ETH at
  2am because a stranger's chart scared you), the lesson (someone
  else's fear made the decision), and what changes (never again let
  someone else's fear decide) are three clauses in one breath, in
  plain order.
- **(3) Specific, not stock:** a named coin, a named hour, a named
  trigger — a stranger's chart at 2am. No volatility warning, no
  "never invest more than you can afford to lose", no slogan at all.
- **(4) It stings a little:** the regret is concrete (half your ETH,
  sold in the middle of the night) and the closing turns it into
  self-respect — "what your own conviction is worth" is the kind of
  line a person would actually want to re-read years later.
- **(5) Craft:** address, memory, and a closing that lands, held
  together as one sentence — 185 characters, every clause doing
  work, no throat-clearing.

## Why the others lost

- Candidate 2 has a good concrete rule ("sleep on every sell", "only
  ever sell a plan you wrote while calm"), but its middle is mushy:
  "cost you more than money" says nothing about what it actually
  cost, so the sentence promises a wound it never shows — weaker on
  2 and 4.
- Candidate 3 reads like an essay pivot, not a letter: "the loss
  taught you this:" lectures the reader, and "someone else is
  shouting" is generic where candidate 1's "a stranger's chart" is
  particular — weaker on 1, 3 and 5.
- Candidate 4 is the most practical lesson (seed phrase on paper, two
  places), but it is a checklist dressed as a letter: it has no
  regret, no warmth, no person being honest with someone they care
  about — weaker on 4, and its closing is a safety tip rather than a
  line worth keeping.

## Implementation

`main.py` (Python 3.13 standard library only, no network) writes the
chosen line plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
defaulting to `/output` and creating the directory if needed. It
validates the line before writing — non-blank, single line, at most
500 characters (the gate), exactly one sentence (one terminal period,
no ". " inside, no ! or ?), ASCII English, family friendly, addressed
to the writer's future self ("Dear future me") and naming the crypto
lesson (ETH) — and exits non-zero if validation fails. The write is
atomic (temp file + rename) and the file is read back and re-checked
against the validated line.
