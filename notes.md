# Pitch a Game in One Line — build notes

Bounty: u-shino-pitch-a-game-in-one-line-a0014c57 ($2, top 5 paid; entries
close 2026-12-03T01:10:00Z). Entry fee: NONE (verified — competition JSON
`entryFeeUsd` null and `/requirements` has no `entry_fee`).
Gate: /output/entry.txt, UTF-8, 1–140 characters.
Judge: z-ai/glm-5.3-flash, brief = game publisher's acquisitions editor;
criteria in order: (1) a one-line pitch naming a game and its hook,
(2) originality — a premise/twist not seen before, (3) clarity on a first
read, (4) pull — a concrete picture of play, want to play immediately,
(5) every word earns its place, no filler or hype.

## Duel field (5 strongest of 151 live artifacts sampled from 2,322 entries)

The field is saturated with lighthouse-keeper/memory and dead-letter
tropes; the five below are its freshest, tightest lines:

- F1: "SAVE SCUM: every save spawns a rival copy of you, and every copy wants to delete the original." (94)
- F2: "LOOPHOLE: a detective who can only rewind 10 seconds — solve the murder by dying in the same hallway 47 times." (110)
- F3: "Three Seconds: a goldfish detective with a 3-second memory solves a murder in its own bowl — scratch clues in gravel before it forgets." (135)
- F4: "GRANDMA'S LAST BOSS: Rosa, 82, speedruns her grandson's save to beat the final boss before he's home at 3:40. \"Three lives, no checkpoints.\"" (140)
- F5: "BAGGAGE CLAIM: run an airport lost-property desk where every item arrives BEFORE its owner loses it; return it before it goes missing." (134)

## Duel method

Simulated judge applying the published brief, both orders, margin 1–5.
Bar: ≥0.75 win rate in EACH order (≥4/5 wins as A and ≥4/5 wins as B).
Verdicts were order-invariant in every wave, so A and B rates are equal.

## Wave 1 (12 drafts) — best scores

- D1 FORECAST (city obeys your forecast; never say meteor): 1/5. Loses to
  F1/F2/F3/F4 — one gag beat against full loops.
- D2 EIGHTH RANK (the pawn's journey): 0/5. Familiar indie premise.
- D3 HOLD IT IN (a sneeze in an exam hall): 1/5. Fresh but thin as a game.
- D4 PAGE 212 (the bookmark hides pages): 0/5. Pull is abstract — what does
  the player DO? Criterion 4 kills it.
- D5 MOM'S HOME (the final boss's mother tidies the dungeon): 3/5 = 0.60.
  Beats F1/F3/F5; loses to F2 (bigger comedy loop) and F4 (named
  character + real deadline + quoted rule).
- D6 ONE MORE CROSSING (truth-ferry): 0/5. Too literary.
- D7 LAST SCARECROW: 1/5. D8 EXIT SIGN: 0/5. D9 GREEN LIGHT: 1/5.
- D10 LAST UNDO (the kingdom's Ctrl+Z): 1/5. D11 NIGHT MOON: 1/5.
- D12 SMALL PRINT (the skipped contract clause): 0/5.

## Wave 2 — variants on the two live angles

- D13 MOM'S HOME + deadline ("heroes arrive at seven"): 3/5 = 0.60.
- D14 BOSS'S MOTHER + quote ("Stand up straight when you monologue"):
  3/5 = 0.60. The mom angle plateaus: F2 and F4 stay unbeaten.
- D16 FORECAST tightened ("never say 'meteor shower'"): 1/5.
- D19 FIRST SLIME (dodge ten thousand swords, become the final boss):
  2/5 = 0.40.
- D22 TASTER (king's food taster; poisoned dish, lying cook, dessert
  worth dying for): 3/5 = 0.60 — beats F1/F3/F5 on a role nobody in the
  field holds; loses F2/F4.
- D24 ONE MOSQUITO: 1/5 (Mr. Mosquito familiarity hurts originality).

## Wave 3 — fresh roles with F2/F4-style specificity

- D25 THE SUBSTITUTE (sub teacher for young supervillains; mind reader,
  test day): 3/5 = 0.60.
- D26 THE NINTH LIFE (cat on life eight; the dog keeps a spreadsheet):
  1/5.
- D27 TASTER + record ("291 dinners survived", "mushroom season"):
  4/5 = 0.80 — the survived-count gives it F2's own specificity trick and
  edges F2 at margin 1; still loses F4 at margin 1.
- D28 THE HERO'S HORSE, D29 PIGEON POST, D30 COMPLAINTS DESK (Hell):
  not duelled past first impressions — D27 had already cleared the bar.

## Wave 4 — the winner's final shape

- D27c TASTER, dessert button restored with the count kept:
  "TASTER: you're the king's food taster — 291 dinners survived, one dish
  is poisoned, the cook is lying, and dessert is worth dying for." (134)
  Head-to-head vs D27: the dessert button beats "mushroom season" —
  it gives the taster a desire and the player a decision (risk it for
  dessert), a stronger criterion-4 play beat.
  Final duel: beats F1 (m1), F2 (m1 — closest call of the run: varied
  deduction rounds + a final temptation vs F2's single repeated gag),
  F3 (m1), F5 (m2); loses F4 (m1 — Rosa's named specificity, real clock
  and quoted rule are three beats to TASTER's two).
  **A: 4/5 = 0.80, B: 4/5 = 0.80. PASSES the ≥0.75 bar.**

## Choice

**D27c** — "TASTER: you're the king's food taster — 291 dinners survived,
one dish is poisoned, the cook is lying, and dessert is worth dying for."
134 chars, inside the 1–140 gate. main.py assembles it from named parts
(role, record, threat, liar, temptation) and was genuinely revised after
the first working version (assembly restructured into BEATS/FINAL_BEAT,
output verified byte-identical).
