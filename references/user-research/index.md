# User Research

**When to use**: Deep understanding of user needs, behaviors, pain points

| Methodology | One-line description | Best scenario | Reference |
| --- | --- | --- | --- |
| **Customer Journey Map** | Full user journey touchpoints, emotions, and pain points visualized | Service optimization, product experience design, cross-department alignment | `customer-journey.md` |
| **Empathy Map** | User's Say/Do/Think/Feel 4-dimension profile | User research kickoff, persona supplementation | `empathy-map.md` |
| **Consumer Decision Journey** | Consider→Evaluate→Purchase→Experience→Advocate non-linear decision journey | Journey optimization, touchpoint design, churn analysis, loyalty loop design | `consumer-decision-journey.md` |
| **Maslow Hierarchy** | Physiological→Safety→Love/Belonging→Esteem→Self-Actualization 5-level needs | User need mining, product positioning, marketing appeal design, upgrade path planning | `maslow-hierarchy.md` |
| **Qualitative Research Plan** | Goal→Method & sample→Screener→Guide→Analysis plan, full study design before fieldwork | Planning interview/diary/usability studies, turning vague research requests into actionable plans | `research-plan.md` |

| **Applied Cognitive Task Analysis (ACTA)** | Elicit the cues, decisions, and stop conditions experts use | Transfer judgment to a novice, interface, or agent workflow | `cognitive-task-analysis.md` |

## Minimum Information Requirements per Methodology

- **Customer Journey Map**: Requires observable user behavior path data or interviews
- **Empathy Map**: Requires at least 1-2 user interview records
- **Consumer Decision Journey**: Requires per-stage touchpoints + experience scores + churn data
- **Maslow Hierarchy**: Requires user interview/behavior data/review mining to determine dominant need level
- **Qualitative Research Plan**: A named decision the research feeds + access to participants matching the target behavior

- **Applied Cognitive Task Analysis (ACTA)**: A bounded task, a real case, and preferably an experienced operator; artifacts alone yield provisional rules.

## Routing Trigger Signals

- "User journey mapping" → Customer Journey Map (primary)
- "Understanding user feelings / pain point empathy" → Empathy Map (primary) ⚡ If need to uncover users' "jobs" → use JTBD (Product & Growth)
- "User persona" (backup) → Empathy Map (as persona supplement) ⚡ If need complete user archetype description → use User Personas (Market Research)
- "Decision journey optimization / touchpoint design / churn analysis" → Consumer Decision Journey (primary)
- "User need mining / marketing appeal design / need hierarchy" → Maslow Hierarchy (primary)
- "Research plan / interview study design / screening questions / discussion guide" → Qualitative Research Plan (primary)
- "We want to talk to users" (vague, pre-fieldwork) → Qualitative Research Plan (primary) ⚡ If data is already collected → use Qualitative Synthesis (Research Methodology)

- "A senior operator knows when to stop, but the SOP only lists steps; how do I teach that judgment to an Agent?" → Applied Cognitive Task Analysis (ACTA) (primary). If only sequencing known steps → Critical Path or Bite-Sized Plan.

## Common Combinations

- **Need mining**: Empathy Map → Customer Journey → JTBD
- **Service optimization**: Customer Journey → SCAMPER (creative improvement)
- **Need level positioning**: Empathy Map → Maslow Hierarchy → User Personas
- **Decision journey optimization**: Consumer Decision Journey → RFM Model (identify key groups) → A/B Test (touchpoint validation)
- **Full interview study**: Qualitative Research Plan (design & recruit) → The Mom Test (interviewing discipline, Product Discovery) → Qualitative Synthesis (analysis, Research Methodology)

## Methodology Mutual Exclusion and Ordering Constraints

| Constraint pair | Rule | Reason |
| --- | --- | --- |
| Empathy Map → JTBD | **Empathy Map first, then JTBD** (need mining scenario) | Empathy Map builds user empathy foundation; JTBD then digs deeper into functional/emotional jobs |
| Empathy Map vs User Personas | **Empathy Map supplements User Personas**, not replaces it | Empathy Map focuses on feeling empathy; Personas focus on complete profile; output purposes differ |
| Qualitative Research Plan vs The Mom Test | **Complementary, not exclusive** — Plan designs the study; Mom Test governs how to ask once in the room | Plan covers who/what/how analysis; Mom Test covers questioning attitude (past facts, not predictions); strongest used together |
