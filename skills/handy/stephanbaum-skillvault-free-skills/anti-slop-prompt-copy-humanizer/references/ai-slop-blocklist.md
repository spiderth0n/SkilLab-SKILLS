# Register-Aware AI-Slop Blocklist & Human Swaps

## 1. Universal AI-Slop Clichés (Flagged in All Registers)

| Robotic AI Phrase | Direct Human Swap |
| :--- | :--- |
| *delve / delves / delving* | "Examine", "test", "look at", or state the claim directly |
| *tapestry / beacon / realm* | Name the actual domain, system, or evidence |
| *testament / cornerstone* | Cite the specific proof or dependency |
| *embark / foster / bolster* | "Begin", "build", "support" |
| *myriad / plethora* | Give the exact count or say "many" / "several" |
| *underscore / pivotal* | "Show", "highlight", "central", or quantify importance |
| *holistic / paradigm shift* | Name the exact scope or change |
| *transformative / groundbreaking / unprecedented* | State the measured before/after or delta |
| *seamless / seamlessly* | "In one step", "without manual setup", or omit |
| *cutting-edge / game-changer* | Name the method, date, or benchmark |
| *elevate / unleash / empower* | State the concrete verb and outcome |
| *unlock the power of* | State the outcome directly |
| *leverage* | "Use" (unless referring to financial or mechanical leverage) |
| *navigate the landscape* | Name the actual market, policy, or problem |
| *synergy / revolutionize* | Name the combined effect or measured gain |
| *It's important to note / It is worth noting* | *Delete — state the fact directly.* |
| *At its core* | *Delete — lead with the main point.* |
| *not only X, but also Y* | Use a direct parallel sentence ("X, and also Y") |

## 2. Marketing & Business Fluff (`marketing` & `conversational`)

| Robotic Phrase / Pattern | Crisp Human Swap |
| :--- | :--- |
| *"In today's fast-paced world"* | *Delete completely — start with the real point.* |
| *"In today's digital landscape"* | *Delete — name the channel or audience.* |
| *"Let's dive in"* | *Delete — start section one.* |
| *"In conclusion"* | End on the sharp action or takeaway *(allowed in `academic` & `technical`)* |
| *"Ultimately, the choice is yours"* | Give one concrete recommendation |
| *"Here's to your success"* | Close with the next step |
| *"Robust"* (non-technical hype) | Name the actual constraint, SLA, or test result |

## 3. Academic & Scholarly AI-Slop Tells (`academic` & `technical`)

| Academic AI Tell | Formal Scholarly Replacement |
| :--- | :--- |
| *multifaceted* | Name the exact factors ("three-part", "institutional and economic") |
| *intricate / intricacies* | "Complex" or specify the interacting mechanism |
| *meticulous / meticulously* | Describe the actual protocol or check |
| *paramount* | "Essential" or explain the consequence |
| *burgeoning* | "Growing" or cite the publication/adoption rate |
| *commendable / linchpin* | Replace with objective evaluation or causal role |
| *garner* | "Receive", "attract", or "draw" |
| *ever-evolving / rapidly evolving* | Give the time window or specific shift |
| *landscape of* | Name the field or literature directly |
| *shed light on* | "Clarify", "identify", or "estimate" |
| *pave the way / paves the way for future research* | Specify the open empirical question |
| *plays a crucial/vital/pivotal/key role* | State the actual mechanism or effect size |
| *a deeper / nuanced understanding* | State what specifically is now explained |
| *serves as a* | "Is" or name its function |
| *comprehensive overview* | "Review" or specify the corpus/range |
| *it is noteworthy* | *Delete — report the finding and its magnitude.* |
| *"In the rapidly evolving..." / "In an era of..."* | Open with the concrete problem or gap |
| *"holds immense promise"* | State the realistic limitation or next test |

## 4. Stacked Hedges & Inflated Verbiage (`academic` & `technical`)

| Bloated Pattern | Tight Scholarly Swap |
| :--- | :--- |
| *could potentially / may possibly / might arguably* | Pick **one** calibrated modal ("suggests", "may", or "is consistent with") |
| *appears to potentially / seems to arguably* | "Appears to" or "is consistent with" |
| *potentially suggests that X may...* | "Suggests that X..." |
| *due to the fact that* | "Because" |
| *in order to* | "To" |
| *utilize / utilizing / utilization* | "Use" / "using" |
| *conduct an investigation into* | "Investigate" / "examine" |
| *a significant number of* | Give the exact `n` or say "many" |
| *facilitate the* | Name the direct action ("enable", "support", or the verb itself) |
| *in the event that* | "If" |
| *with regard to* | "On" / "for" / "regarding" |

## 5. Protected Domain Terms (Do NOT Flag in `academic` / `technical`)

Never penalize precise technical or scholarly language in `academic` or `technical` mode:
- **Statistical & econometric terms:** `heteroskedasticity-robust`, `cluster-robust`, `outlier-robust`, `statistically robust`, `robust standard errors`, `robust regression`, `robust estimation/estimator`, `robust inference`, `robustness check/test`, `robust to/across/against`.
- **Engineering terms:** `robust error handling`, `fault-robust`, `numerically robust`, `robust optimization`, `robust control`.
- **Scholarly structure:** `"In conclusion"` as a section or final-paragraph marker.
- **Legitimate single hedges & methods passive voice:** One calibrated modal (*may*, *suggests*, *appears*) and up to **40%** passive sentences in `academic` (**25%** in `technical`).
