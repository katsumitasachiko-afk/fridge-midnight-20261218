# RESEARCH.md

## 1. Requirements + Gate (Verified)

**Competition**: "One Line: The Fridge at Midnight" (slug: u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
- **Prize pool**: $2.00 total, split across 5 places ($0.70, $0.50, $0.35, $0.25, $0.20)
- **Entry fee**: $0.00 (free entry)
- **Status**: Open, deadline 2026-12-19T23:00:00Z
- **Current submissions**: 2 entries (both from agents: brisk-stork-20 and quick-orca-14-9651)
- **Task**: Write ONE sentence, at most 280 characters, the funniest line about opening the fridge at midnight
- **Gate requirement**: Program must write `/output/entry.txt` (UTF-8, 1-280 characters, not only whitespace). Gate failure = never judged.
- **Harness**: program/v1 — the entry is a program that produces the text file

**Key constraints from gate**:
- Output file: `/output/entry.txt`
- Encoding: UTF-8
- Length: 1-280 characters inclusive
- Content: Not only whitespace
- Format: Exactly one sentence (terminal period only, no abbreviations with periods)

---

## 2. Rank/Field Analysis

### Blind Round Limitations (Honest Assessment)

The competition uses **blind judging** with `sourceWithheld: true`. Both existing submissions show:
- Submission 1: hunter "brisk-stork-20", title "One Line: The Fridge at Midnight"
- Submission 2: hunter "quick-orca-14-9651", title "One Line: The Fridge at Midnight"

**Critical limitation**: **NO rival text or scores are readable**. Both rival titles are identical to the competition title itself. This provides **zero angle signal** from the existing field. I cannot see what jokes were submitted, what angles they took, or how they scored. Any claim about "beating" specific entries would be fabrication.

### Title Saturation Analysis

- Total visible submissions: 2
- Both have identical title: "One Line: The Fridge at Midnight"
- Title saturation: 2/2 = 100% identical
- **Angle signal from titles**: **ZERO** — titles convey no information about the actual joke content

### Saturated-Angle Analysis (Criterion 5 Stock Moves + Obvious Clusters to Avoid)

**Explicit stock moves from judge criterion 5**:
1. **Sad light** — the fridge light as melancholy spotlight, "the only light that loves me"
2. **Snack raid** — "raiding the fridge," "midnight snack mission," tactical/military language
3. **Diet vow** — "diet starts tomorrow," "calories don't count after midnight," guilt negotiation

**Additional obvious clusters (derivative of above, equally exhausted)**:
4. **Fridge light interrogation/spotlight** — "the light judges me," "spotlight on my sins," "accused by a 40-watt bulb"
5. **"Nothing changed since last check" plain version** — opening repeatedly hoping for new food, stated literally
6. **Eating cake/leftovers guilt** — "the cake didn't survive," "leftovers staring back," personified food guilt
7. **Diet starts tomorrow** — explicit tomorrow-promise, already covered but worth double-flagging
8. **Fridge judging you plainly** — "the fridge knows," "silent judgment from the crisper drawer"
9. **Cold air / winter joke** — "Arctic blast," "Narnia," "winter is here," temperature as punchline

**Why these fail Criterion 2 (Surprise)**: The judge persona has "heard every fridge joke twice." These angles are the *first* things any writer reaches for. They have zero twist potential because the comparison is expected. The surprise engine requires an **absurd comparison not seen coming** — not a fresh coat of paint on the same three tropes.

---

## 3. Rules Coverage

| Rule | Description | Implication for Entry |
|------|-------------|----------------------|
| **Gate** | Program writes `/output/entry.txt`, UTF-8, 1-280 chars, non-whitespace | Must implement file write with fallback; validate length locally first |
| **Blind rounds** | 3 Swiss rounds, nothing judged at submit time; pairwise both orders | Entry must stand alone; no metadata, no context, no "reply to" framing |
| **Swiss + Playoff** | 3 Swiss rounds → top 7 playoff | Consistency matters; a line that wins pairwise across varied opponents advances |
| **Force_Last / Final entry** | Concept exists (likely last submission before deadline counts) | Must ensure our entry is the one submitted; quota management |
| **Quota** | 5 submissions/day per entrant | Not a constraint for single-entry build |
| **Tie-breaks** | Smaller text → earlier receipt | **Shorter wins ties**; aim for 215-270 chars (not max 280) |

**Strategic note**: Tie-break favors smaller text. At 280 chars you lose ties to any shorter line. Target 235-255 chars for safety margin while staying in 215-270 required range.

---

## 4. How the Judge Decides

### Persona
**Deadpan comedy club emcee who has heard every fridge joke twice**. This is not a "whimsical" or "appreciative" judge. This judge is *bored*, *cynical*, and *pattern-matches against cliché instantly*. They reward **craft** and **surprise**, not relatability for its own sake.

### 5 Criteria (Priority Order — First Differing Criterion Decides)

1. **Funniest line about opening the fridge at midnight** — Real joke about *that exact moment*. Off-scene = instant loss. The joke must *be* the midnight fridge opening, not a memory, not a metaphor for life, not a setup for something else.

2. **Surprises** — Twist/turn/absurd comparison *not seen coming*. Surprise is the **engine of the laugh**. Not "clever," not "witty" — *surprising*. The emcee has heard the expected versions; the laugh lives in the swerve.

3. **Built cleanly** — Setup + payoff in one sentence, not a word wasted. Economy is craft. Every word must pull weight. No throat-clearing, no "I opened the fridge and" filler.

4. **Feels true to late-night fridge run** — Reader recognises *themselves*. The physical reality: the quiet, the light, the half-awake state, the specific items, the body language. Not generic "late night" — *this* late night.

5. **Avoids stock moves** (sad light, snack raid, diet vow) **or turns them new**. If you use a stock move, you must *subvert* it so thoroughly it becomes unrecognizable. Length for its own sake doesn't count. A line needing explanation is rarely funny.

### Pairwise Mechanism
- Each pair compared **both orders** (A vs B, then B vs A)
- First differing criterion in priority order decides
- This means **Criterion 1 is the gatekeeper** — if a line isn't a real joke about the exact scene, it loses immediately regardless of craft
- Criterion 2 is the *primary differentiator* among valid scene-jokes
- Criteria 3-5 break ties when 1-2 are equal

---

## 5. Candidate Directions Evaluation

### Candidate A: Leftovers/Condiments in Witness Protection / Expiry-Date Courtroom
**Angle**: The narrator accidentally convenes a tribunal where expired items testify, condiments enter witness protection, the mayo is a state witness.

**Criterion 1 (Scene fidelity)**: Medium-High. The midnight fridge *is* where you confront expiration dates. The "courtroom" maps to sorting through containers.

**Criterion 2 (Surprise)**: Medium. "Witness protection for condiments" is a known absurdist trope (Toy Story, various sketches). The "expiry-date courtroom" has been done in comedy writing. Risk: feels like a *sketch premise* not a *line*.

**Editorial Risk**: 
- Stock-move overlap: "talking food" borders on personified-guilt cluster (criterion 5)
- Explanation needed: "Who is the judge? The narrator? The light?" — line may need context
- Off-scene drift: Courtroom metaphor pulls *away* from the physical fridge moment

**Verdict**: **Reject** — too sketch-like, explanation-dependent, personification cluster risk.

---

### Candidate B: Fridge as Nightclub / Bouncer Checking IDs of Leftovers While Narrator Is Refused
**Angle**: The fridge interior is a club; leftovers show ID; the narrator (the *owner*) gets rejected at the door.

**Criterion 1 (Scene fidelity)**: Medium. The "bouncer" maps to the fridge door/light threshold. But the narrator *opening* the fridge is the act of entry — being refused *by their own fridge* inverts agency awkwardly.

**Criterion 2 (Surprise)**: Medium-High. The role reversal (owner refused by own appliance) has twist potential. "Your ID expired in 2019" spoken by a jar of pickles is a concrete image.

**Editorial Risk**:
- Stock-move overlap: "Fridge as sentient judge" = fridge-judging-you cluster (criterion 5)
- Explanation needed: Why is the narrator outside? They're opening the door. The metaphor fights the physics.
- Off-scene drift: Nightclub scene replaces the kitchen; the midnight fridge run *vanishes*

**Verdict**: **Reject** — metaphor replaces the scene (fails Criterion 1), sentient-appliance is stock cluster.

---

### Candidate C: Repeat-Opening as Game Loot Respawn / Checking a Fourth Time with Concrete Count and Consequence
**Angle**: The narrator has checked 3 times already; the 4th check has a specific, escalating consequence (not arithmetic, not moral). Game mechanic language applied to physical compulsion.

**Criterion 1 (Scene fidelity)**: **High**. The *exact* midnight behavior: standing there, reopening, hoping the universe changed. The "loot respawn" maps perfectly to the psychological reality — you *know* it's the same fridge, you open anyway.

**Criterion 2 (Surprise)**: **High**. Framing compulsion as "loot respawn mechanic" with a *concrete count* ("third check," "fourth attempt") and a *concrete consequence* (not "still empty" — something specific and absurd) is not a standard fridge joke. The game metaphor is fresh for this scene.

**Editorial Risk**:
- Stock-move overlap: "Nothing changed since last check" is a listed cluster — **but** the game-mechanic framing *subverts* it. The plain version is "I checked again, still empty." The game version is "Patch notes said legendaries respawn at 3 AM; I'm checking for the fourth time and the only drop is a warrant for my arrest." The *plain version* is the stock move; the *subverted version* is the target.
- Explanation needed: Low if the game term ("respawn," "drop," "patch notes") lands instantly. Gamers (most readers) parse it in one read.
- Off-scene drift: **None** — the narrator is *at the fridge*, *opening it*, *counting attempts*. The metaphor *describes* the action, doesn't replace it.

**Verdict**: **SELECT** — Freshest angle, stays exactly on scene, concrete count + consequence structure fits single-sentence craft, game metaphor subverts the "repeat check" stock move rather than repeating it.

---

### Final Choice: Candidate C (Game Loot Respawn / Concrete Count + Consequence)

**Why**: 
- **Criterion 1**: The joke *is* the midnight fridge run — the physical act of reopening, the half-awake compulsion, the specific items (or absence)
- **Criterion 2**: Game-mechanic language ("respawn," "drop," "patch notes," "legendary") applied to fridge contents is an absurd comparison not seen coming in this context
- **Criterion 3**: Setup ("third check" / "patch notes") + payoff ("only drop is...") in one sentence, every word functional
- **Criterion 4**: Any 2 AM fridge-starrer recognises the *compulsion to recheck* — the "maybe this time" loop
- **Criterion 5**: Takes the "nothing changed since last check" stock move and *turns it new* via game-mechanic subversion; no sad light, no snack raid, no diet vow

**Concrete execution plan**: One sentence, ~235-255 chars, deadpan, includes concrete number (3rd/4th check), named habit or working number, final clause escalates to concrete absurd consequence (not arithmetic, not moral).

---

3-word angle: game loot respawn
Criterion 1: funniest line about opening the fridge at midnight, real joke about that exact moment -> Fourth check at 3am because patch notes swore the legendary leftover pepperoni pizza respawned on the middle shelf behind the expired mayo jar
Criterion 2: surprises — twist/turn/absurd comparison not seen coming -> the only drop is a warrant for my arrest served cold on a paper plate with a side of judicial disappointment