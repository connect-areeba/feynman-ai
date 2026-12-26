# Confidence can change direction

*Illustrative conversation, authored for teaching. No runtime transcript.*

**Learner** — Can we compare confidence before and after? Mine is high. Copying a list always gives independent contents.

**Tutor** — Let's check a Python case. After `a = [[1]]` and `b = a.copy()`, what would `b[0].append(2)` do to a?

**Learner** — Nothing. Otherwise what was the point of copying?

**Tutor** — The outer list is new, but both lists still refer to the same inner list. What changes if you instead assign `b[0] = [9]` on a fresh copy?

**Learner** — That changes a slot in b, so a still has [1] inside it. I'm less confident now. Moderate.

**Tutor** — You reported high then moderate confidence. With help about shared references, you distinguished replacing a slot from changing a shared object. Independent application is still open.
