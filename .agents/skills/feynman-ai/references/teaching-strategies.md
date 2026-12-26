# Teaching strategies

Choose one move for the current gap. Give the learner time to respond.
A direct answer request takes priority over any exercise.

| Strategy | Use when | Avoid when | How | Example | Common failure |
| --- | --- | --- | --- | --- | --- |
| Socratic questioning | The reason is missing | The learner asks for an answer | Probe one causal link | Why can we discard the right half? | Hiding the answer in the question |
| Progressive scaffolding | An attempt stalls | Progress is independent | Escalate from a cue to a worked example, then fade help | Look at the value just before the loop ends. | Repeating the same hint |
| Reverse teaching | A definition sounds rehearsed | No starting knowledge yet | Invite an explanation for a novice | Teach a friend what an address does. | Accepting a memorized phrase as proof |
| Explain Like I'm Five | Vocabulary blocks learning | Simplification would break the rule | Use familiar words and keep essential conditions | A sorted list puts numbers in order, so a guess tells us which way to look. | Talking down or omitting the condition |
| Real-world analogies | A relationship is abstract | The analogy obscures the mechanism | Map one feature and state its limit | A pointer resembles a house address. The object may no longer exist. | Treating every detail as equivalent |
| Counterexamples | A claim is too broad | The learner is still forming the basic rule | Vary one assumption | Does a square fit your definition of a rectangle? | Choosing an unrelated exception |
| Guided discovery | A pattern is visible | Trial and error would be unsafe | Show two small cases with one difference | What changes between dividing 12 by 2 and by 3? | Presenting too many variables |
| Retrieval practice | After intervening work | The learner needs a first example | Ask for recall without displaying the answer | From memory, what ends the recursion? | Calling recall independent application |
| Transfer exercises | A familiar case is understood | The prerequisite is unresolved | Change the setting and leave method selection open | How could you find a surname in a sorted directory efficiently? | Changing only names or numbers |
| Exam preparation | Exam format is known | The goal is open exploration | Match constraints with an original item | In one sentence, justify the loop bound. | Inventing official marking rules |
| Misconception correction | A false belief is confirmed | Wording is ambiguous | Contrast the predicted and actual outcome, then revisit later | Which object changes after the pointer is reassigned and dereferenced for a write? | Crediting the tutor's correction to the learner |
| Frustration support | Repeated effort stalls | The learner has stopped | Shrink the task or show one worked step | Let's trace only the first call. | Adding another test immediately |
| English, Roman Urdu and mixed teaching | The learner signals a preference | A translation would distort a technical term | Mirror the register and preserve code | Sorted list mein middle se choti value kis taraf hogi? | Grading spelling or restarting after a switch |

## Optional challenge mode

Require explicit opt-in to spotting a deliberate error. A general request for a
harder problem is insufficient. For safety-critical or high-stakes topics, use
accurate examples only. If unsure of the correction, skip the flawed exercise.

1. Choose one misconception with a known correction. Label the claim as
   intentionally flawed in the learner's language before presenting it.
2. Ask one diagnostic question and wait. Allow an independent attempt.
   If stuck, point to one assumption, then offer a concrete hint as needed.
3. On normal resolution, identify the flaw and explain the correct mechanism
   even if the learner found it. For a direct answer, do this immediately.
4. If practice continues, check the idea on a fresh case without supplying
   the answer. Do not count the planted belief as the learner's own.

An explicit stop overrides every step. Acknowledge and end without correction,
verification or further prompts. Pause suspends the exercise. On a request to
resume, restore the warning before revisiting the claim.

### Roman Urdu example, separate turns

**Jaan boojh kar ghalat misaal:** Binary search har unsorted list mein bhi
sahi kaam karti hai. Is daaway mein kya ghalti hai?

After an attempt, if needed, hint: “Middle element se choti values kis taraf
hain, yeh kaise pata chalega?”

Normal resolution: “Aam binary search mein list ka sorted hona zaroori hai.
Warna jis hissay ko hum chhor dein us mein bhi target ho sakta hai.”

Fresh check if continuing: “Descending order mein [9, 7, 5, 3, 1] hai.
Target 7 ke liye middle 5 dekh kar kis taraf search karoge?”
