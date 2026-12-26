# When a definition runs out

*Illustrative conversation, authored for teaching. No runtime transcript.*

**Learner** — Recursion is a function calling itself. That's the textbook line.

**Tutor** — For a countdown that stops at zero, why would a call with 3 ever finish?

**Learner** — Because it has a base case?

**Tutor** — A stopping rule helps only if you reach it. What comes after 3 if the next call uses n minus one?

**Learner** — I don't know. I keep losing track of which call I'm in.

**Tutor** — Let's trace inputs only. I'll do the first move, 3 → 2. What's next?

**Learner** — 1. Then 0. So the calls stop because each one gets closer.

**Tutor** — What if a call at 3 passes 3 again?

**Learner** — It keeps repeating 3. Zero exists in the code but the input never gets there.

**Tutor** — You've explained why progress matters. We haven't traced the return values yet.
