# Stakeholder interviews: summaries

Summaries of the stakeholder interviews and feedback rounds behind Demos 3–5. Everyone is named by role only, and so is
their company. The full recordings and transcripts stay with the team and are not published.

## Round 1: owner's rep for a school district (mid-quarter interview, before Demo 3)

**Who:** the owner's project manager who reviews every change proposal on a public school project.

**What we heard**
- Contract markups can be checked: they "are defined. If they're not defined in the contract, there's a problem."
- People still decide. The agent's output should feed his review, not replace it.
- "Garbage in, garbage out": the inputs decide everything.
- His own tool already does the pricing math. The costly disputes are about delays, site conditions and permitting.

**What we changed**
- Demo 3's owner agent follows his review order: cover sheet, backup tie-out, markups against contract limits, scope match.
- Delay, site conditions and permitting go to a person ("needs a person").
- Every flag quotes the clause behind it, so the check happens earlier and is specific to the contract.

## Round 2: construction manager from a large national general contractor (class visit, between Demo 3 and Demo 4)

**Who:** a construction manager who has run projects from a $5M school renovation to a $2B corporate campus. Spoke to the class about how his company uses AI.

**What we heard**
- His company built its own internal AI assistant and has a corporate agreement with one AI vendor. Public chat tools are not allowed, because "once we plug that information in, it ends up going out into other places, and we no longer control it."
- RFIs are prioritized by hand, every week: the team marks the "hot" ones in the RFI log and gives the architect dates before the owner-architect-contractor meeting. Procore does not prioritize. Priority is always cost: "Money and time are very synonymous."
- Strong design quality control up front removes most RFIs: three near-identical schools went from hundreds of RFIs to 60 by the third.
- He would never send AI output to the design team without a person reviewing it, and he can tell when subcontractors paste AI text.
- On public GC/CM work, markups and notice terms are close to boilerplate because state law sets them. Private contracts are negotiated and vary.
- Design-build works because the contractor can call the architect and talk through cost before a finish is chosen.

**What we changed**
- The AI runs on free local models on the user's own machine (Ollama). No API keys, nothing sent to a cloud AI provider.
- Every AI step logs a receipt: model, citations, and who accepted it.
- AI output is always a draft a named person accepts before it goes to anyone.

## Round 3: owner's rep for a school district (Demo 3 prototype review, before Demo 4; recorded with permission)

**What we heard**
- He liked the two-step check (confirm the numbers, then check) and the whole team "literally working off the same pages."
- He would rather a proposal come back with comments than be returned outright.
- Next layer of value: schedule. Is the change on the critical path? Use the baseline schedule and its updates.
- Work out what a day of delay costs from the schedule of values and general conditions.
- Review delays by the architect or owner are a real source of claims.
- Asked about AI safety standards and certifications, and a direct Procore link.
- Pointed us to public records for real data.

**What we changed**
- Demo 4's delay check: time impact against the latest schedule update, critical path only, with cost per day from the contract rate.
- Review clocks from the contract (architect 14 days, RFI 10 days).
- The platform: one record from sub to owner, where each party sees what its contract allows.
- The two-step check is now required before a proposal can be sent.
- Real data: public RFI logs and contracts from state agencies, used in Demo 4 (173 RFIs) and Demo 5.

## Round 4: course instructor (Demo 3 and Demo 4 feedback)

**What we heard**
- Demo 3 ran on older models (llama3.1:8b, qwen2.5:7b). Move to newer ones and test on real data.

**What we changed**
- Demo 4 compared gemma4:12b, qwen3.5:9b and llama3.1:8b on 173 real RFIs.
- Demo 5 settles on gemma4:12b, the model whose quotes checked out most often and that handed off to a person most often when an answer needed new information. It is re-tested on new real RFIs from nine more public projects (see the README).
