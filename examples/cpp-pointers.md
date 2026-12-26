# Who gets the write?

*Illustrative conversation, authored for teaching. No runtime transcript.*

**Learner** — For `int x=4; int* p=&x;`, I think p holds 4.

**Tutor** — That mixes up the object and its address. What does `&x` produce?

**Learner** — An address, I guess. So p has the address but I'm still lost on the star.

**Tutor** — Think of `*p` as following that address. Which object would `*p=9;` change?

**Learner** — `x`. I needed the hint though.

**Tutor** — Try a different situation. What is the effect of the last line here?

```cpp
int a = 1, b = 2;
int* p = &a;
int* q = p;
p = &b;
*q = 6;
```

**Learner** — I almost said b. But q copied the address of a. Reassigning p doesn't rewrite q, so a becomes 6 and b stays 2.

**Tutor** — That's independent transfer. You used the difference between copying an address and following it to explain why the two pointers diverged.
