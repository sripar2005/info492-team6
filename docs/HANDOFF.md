# Final submission: team handoff

**Status (Dec 4, 4 am): everything is done.** gemma4:12b ran on 239 new real RFIs and on every other AI step. The site, RFI Lab and README are updated.

## What's already done
- **Demo 5 (final demo):** we settled on one model, **gemma4:12b**, because in Demo 4 its quotes checked out most often (90%) and it handed questions to a person most often when the answer needed new information (67% vs 33% for llama3.1). Demo 5 re-tests it on real RFIs it has never seen, from 9 more public projects (from our "more RFIs" list), and re-runs every other AI step in the product on it.
  - Page: https://info492-team6.vercel.app/research/demo5/
  - **Results (gemma4:12b, Demo 4 → Demo 5):** quotes found word for word 90% → 89%; answers fully backed by their quotes 92% → 86%; handed to a person when the answer needed new information 67% of 9 → 85% of 34; yes/no right/wrong/no call 5/2/8 of 15 → 9/8/35 of 52 (always answering "no" matches 67%). **Trust held up on new data; deciding didn't.**
  - Other AI steps on gemma4 (synthetic tests): PDF reader 120 of 121 fields (llama3.1: 121); record drafter right cause 13 of 15 held-out, numbers hidden (llama3.1: 9). Delay drafter: 3 of 5 held-out change orders exact (llama3.1: 2). The website's saved drafts now come from gemma4. **One exception:** gemma4 failed the contract term reader (all three readings of one contract were invalid output, and it got 11 of 15 on the held-out contract vs llama3.1's 12), so that one step stays on llama3.1:8b. Say so if asked why we didn't fully switch.
  - RFI Lab, each RFI side by side: https://info492-team6.vercel.app/app/#runs
- **GitHub README:** fully rewritten for the final submission: all 5 demos, the RFI Lab (our Agent runs page), what runs where (nothing runs continuously in the cloud; GitHub Actions on demand, Vercel static site, Supabase database), code, data, prompts, dependencies. https://github.com/sripar2005/info492-team6#readme
- **Interview summaries** (roles only, no names): [`docs/interviews.md`](interviews.md)
- **Sri's paper sections:** whether Demos 1–5 validated the thesis. Below, once the results are in.

## What each of you still owes
- [ ] **Contribution statement** in the README, last section: `[name], INFO 492 C, [contribution]`. Edit it on GitHub, or send it to Sri.
- [ ] **Paper (Google Doc):** your sections, including the personal reflection on the construction industry. Paste Sri's sections in from below.
- [ ] **Slides (Google Slides, 10 min max, including the live Demo 5):** suggested outline below.
- [ ] **Submit:** slides link, GitHub repo link, paper link, final demo link (https://info492-team6.vercel.app/research/demo5/), contribution statements.

## Suggested slide outline (10 minutes)
1. Title and team (15 s)
2. Thesis from Week 2 (30 s)
3. Verdict: partly true (see the paper section below) (45 s)
4. Demos 1–3: what each tested and the result (1.5 min)
5. Demo 4: one record, sub to owner, plus 173 real RFIs (1 min)
6. Demo 5: why gemma4:12b, and did it hold up on new data (1.5 min)
7. Live demo (3 min): research/demo5 page, then the RFI Lab Demo 5 tab with one RFI side by side, then the product as a GC
8. Reflection: where construction can improve (1 min)
9. Links (15 s)

## Sri's paper sections (about 560 words; paste into the Google Doc)
The rest of the paper (intro, personal reflection on the construction industry) is yours, and should come to about 440 words to reach 1000.

### Did our experiments validate the thesis?

**Verdict: partly. As written, the thesis is false; a narrower version is true.**

Our Week 2 thesis claimed that an agent checking each construction handoff against the contract could catch rule violations when the paperwork is submitted, instead of in a post-payment audit, while people make every decision. We tested it in five demos and set each target before running.

**Reading the contract: validated.** In Demo 1 the agent pulled 94.4% of the core pricing and notice rules (117 of 124) out of a synthetic GC/CM contract, against a target of 85%, and every quote it gave was real. In Demo 2 it classified 30 of 30 documents correctly on two sets, one written independently by a teammate, and cited the right notice rule. Deadlines were right 30 of 30 times when code counted the days, and 29 of 30 when the model did.

**Catching violations at the handoff: not validated by agents.** This is the core claim, and Demo 3 did not support it. Four role agents reviewed 36 synthetic change proposals with 33 seeded violations. On llama3.1:8b they caught 22 (67%), and on qwen2.5:7b only 16, against a target of 85%. They also flagged all 10 clean proposals. Plain code checks of the contract's arithmetic caught 23 with no false alarms, and a no-AI keyword checker caught 28. The agent was not what caught the violations.

**Grounding answers in real documents: validated for drafting, not for deciding.** In Demo 4 we moved to real data: 173 RFIs with the answers the agencies published, from six public projects. On the 55 RFIs all three models finished, gemma4:12b's quotes were found word for word 90% of the time, and 92% of its answers were fully backed by their quotes. But on yes/no questions, no model beat simply answering "no" (73%). Demo 5 settled on gemma4:12b and re-tested it on 239 new RFIs from nine more projects. Trust held up: 89% of its quotes checked out, 86% of its answers were fully backed, and it sent 85% of the questions that needed new information to a person. Deciding did not hold up: on 52 yes/no questions it committed to an answer only 17 times and was wrong on 8 of them. We also re-ran the product's other AI steps on gemma4:12b. On the record-drafting test it found the right cause document 13 of 15 times with the numbers hidden (llama3.1:8b: 9 of 15), and it read 120 of 121 fields off sample PDFs. It failed one step, though: every reading it made of one contract was invalid output, so contract term reading stays on llama3.1:8b.

**Earlier than an audit: designed, not measured.** ClauseStream runs its checks the moment a proposal is submitted, so the timing part of the thesis is built into the product. We never measured it on a live project, though, so it remains a design property, not a result.

**Limits.** Demos 1–3 used synthetic contracts and proposals that we wrote with AI assistance. The real RFIs are bid-phase questions only, we used one prompt, the yes/no samples are small, and everything ran on free 4-CPU machines.

**What we would claim now.** Code checks the arithmetic and the contract's limits. A small, free, local model reads the documents, drafts answers and quotes its sources, and code verifies every quote. A person makes every decision. That combination catches violations at submission with evidence anyone can check; an agent on its own does not.

## Talking points for the reflection (from our interviews, if useful)
- RFIs get prioritized by hand every week, by cost ("money and time are very synonymous"), and Procore doesn't help with that.
- Strong design quality control up front cuts RFIs the most. One firm went from hundreds of RFIs to 60 by the third of three near-identical schools.
- Firms won't paste contracts into public AI tools, which is why our AI runs on local models.
- Public GC/CM markups are close to boilerplate set by state law. Disputes are about delay, site conditions and permitting, not arithmetic.
- Full summaries: [`docs/interviews.md`](interviews.md)
