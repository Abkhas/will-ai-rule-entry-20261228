# SPDX-License-Identifier: MIT
"""Will AI Rule the World by 2030? — one answer, one reason.

The brief asks for plausibility first, then a reason that is clear at
once and bold rather than timid. So the real contest is not Yes vs No
in the abstract; it is which side can name a mechanism a judge
instantly believes, in a single image, without hedging.

Lanes weighed in-session:

1. Breaker / grid lines (the rival No lane): "someone can always pull
   the plug / cut the power." Plausible and clear, but it is the
   field's default image — whoever says it first owns it, and saying
   it second reads as a copy. It also undersells the problem: a
   frontier system is not one machine on one switch, so a careful
   judge can discount it as a cartoon.

2. Bailiff / verdict lane: AI as the court's officer rather than the
   judge — it executes orders, humans still sentence. A neat demotion
   metaphor, but it needs a beat of explanation (who is the judge?)
   and it concedes the AI is already inside the palace, which blurs
   the No.

3. Blame-owning Yes lane: "Yes — because humans will hand it the keys
   to dodge blame for hard decisions." This is the strongest Yes I
   found: it gives a human motive, not just capability growth, and
   "rule by delegation" is genuinely plausible by 2030. It loses on
   the word "rule": a scapegoat with a dashboard is still fired the
   moment it embarrasses its owners, so the line proves influence,
   not sovereignty — and a No that names that firing power beats it.

4. Jail / arrest lane: "No — we can still arrest its owners / jail
   the model." Punchy, but arresting a model is a category joke, and
   arresting owners concedes the model itself is untouchable, which
   argues the other side.

Champion — rent / evict reframing: "the most powerful AI will still
rent its body: chips, power and permission from governments that can
evict it overnight." This keeps the breaker lane's truth (physical
dependence) but upgrades it from a switch to a tenancy. "Rent its
body" is the bold, graspable image: however smart the tenant, it
owns none of the building. The colon list — chips, power and
permission — makes the dependence concrete and triple-locked
(hardware, energy, law), so no single workaround saves it. "Evict
overnight" gives the landlord a legal, mundane, overnight remedy,
which is more plausible than a dramatic plug-pull and lands the No
without denying AI's power: "most powerful" concedes capability up
front, then denies sovereignty. That concession-plus-demotion is
why it should beat both the copycat breaker lines and the
blame-owning Yes: it agrees the AI will be mighty, and still shows
it holding a lease, not a crown.

The line is 133 characters, inside the 1-280 gate, starts with No,
and is written as exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "No — by 2030 the most powerful AI will still rent its body: "
    "chips, power and permission from governments that can evict "
    "it overnight."
)


def main() -> None:
    assert LINE.startswith("No"), "line must start with No"
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "line must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
