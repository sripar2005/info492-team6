# ClauseStream · INFO 492 C, Team 6

Yousuf Shaik, Sriharshith Paruchuri, Nithika Yechuri · University of Washington Information School, Autumn 2026

**Thesis (Week 2).** An agent that checks each construction handoff (RFI answer → change notice → priced proposal → change order) against the contract can catch rule violations when the paperwork is submitted, instead of in a post-payment audit. People make every decision. Project lens: the Webster School audit (Seattle Public Schools, 2023).

**Live site:** https://info492-team6.vercel.app · **Final demo (Demo 5):** https://info492-team6.vercel.app/research/demo5/ · **Product:** https://info492-team6.vercel.app/app/

## Contents
1. [The demos at a glance](#the-demos-at-a-glance)
2. [Demo 1](#demo-1-rules-extractor) · [Demo 2](#demo-2-change-classifier) · [Demo 3](#demo-3-role-agents-on-priced-change-proposals) · [Demo 4](#demo-4-one-record-sub-to-owner-and-real-rfis) · [Demo 5](#demo-5-one-model-gemma412b-tested-on-new-real-rfis)
3. [The RFI Lab (Agent runs)](#the-rfi-lab-agent-runs)
4. [Hosted systems](#hosted-systems-what-runs-where)
5. [Code](#code) · [Data](#data) · [Prompts](#prompts) · [Dependencies](#dependencies) · [Interviews](#interviews)
6. [Run it](#run-it) · [Tests](#tests) · [Database](#database-supabase) · [Not built](#not-built)
7. [Contribution statements](#contribution-statements)

## The demos at a glance

| Demo | Date | Question it tested | Data | Model | Result | Page |
|---|---|---|---|---|---|---|
| 1 · Rules extractor | Oct 15 | Can a contract's pricing and notice rules be pulled out in a checkable, cited form? Target 85% | Synthetic GC/CM contract modeled on Webster; 132-rule answer key | Claude (API) | **94.4%** of core rules (117 of 124), every quote real. Met | [/demo1/](https://info492-team6.vercel.app/demo1/) |
| 2 · Change classifier | Oct 22 | Is a document a clarification or a change, which notice rule applies, and by when? Target 85% | 60 synthetic documents, two sets (one written independently by a teammate) | Claude (API) | **30 of 30** on both sets, right notice rule; dates right 30/30 when code counts the days, 29/30 when the agent does. Met | [/demo2/](https://info492-team6.vercel.app/demo2/) |
| 3 · Role agents | Nov 13 | Can agents at each handoff catch seeded pricing and notice violations at submission? Target 85% | 36 synthetic change proposals, 33 seeded issues | llama3.1:8b, qwen2.5:7b (free, local) | Agents **22 of 33** (llama) and 16 of 33 (qwen), and flagged clean proposals (10 of 10 on llama). Code-only checks 23 of 33 with no false alarms; a no-AI keyword checker 28 of 33. Not met | [/demo3/](https://info492-team6.vercel.app/demo3/) |
| 4 · One record + real RFIs | Nov 20 | A shared record from sub to owner; can an agent draft RFI answers grounded in real project documents? | 173 **real** RFIs with official answers from 6 public projects; synthetic sample project for the platform | gemma4:12b, qwen3.5:9b, llama3.1:8b | On 55 RFIs all three finished: quotes real 90% / 86% / 73%; no model beat always answering "no" on yes/no (73%) | [/research/demo4/](https://info492-team6.vercel.app/research/demo4/) |
| 5 · One model, new data | Dec 3–4 | Does the model we chose for trust (gemma4:12b) hold up on real RFIs it has never seen, and on every other AI step? | 239 **real** RFIs from 9 more public projects; Demo 3–4 synthetic tests re-run | gemma4:12b | Quotes real 89% (Demo 4: 90%); handed 85% of new-information questions to a person; yes/no still fails (wrong on 8 of the 17 it committed to) | [/research/demo5/](https://info492-team6.vercel.app/research/demo5/) |

Each demo's folder has its own README with targets set before running, data notes and limits.

## Demo 1: Rules extractor
`demo1/`. Reads a synthetic GC/CM agreement and lists every pricing and notice rule with an exact quote, scored against a 132-rule answer key. Result: 94.4% of core rules, 100% of quotes found word for word. Main gap: a rule that points to another section ("notice under 6.2(a)") didn't inherit that section's deadline, which Demo 2 tested. Details: [`demo1/README.md`](demo1/README.md).

## Demo 2: Change classifier
`demo2/`. For 60 documents a GC receives, decides clarification vs. possible change, cites the notice rule and gives the deadline. The model picks the rule; code (`deadlines.py`) counts the days. Set B was written by Yousuf Shaik independently of the classifier. Details: [`demo2/README.md`](demo2/README.md).

## Demo 3: Role agents on priced change proposals
`demo3/`. Four agents (sub, GC/CM, architect, owner's PM) each review a priced change proposal from their own seat, quote the clause, and hand off a JSON envelope. Moved to free local models after a CM told us firms won't send contracts to cloud AI. The agents missed the target and over-flagged; plain arithmetic moved into code (`rules.py`) did better, and the same small model read 121 of 121 fields right when asked only to copy numbers off a PDF (`extract.py`). That led to the product's rule: the model reads, code checks, a person confirms. Details: [`demo3/README.md`](demo3/README.md).

## Demo 4: One record, sub to owner, and real RFIs
The product at [`/app/`](https://info492-team6.vercel.app/app/): landing page, sign-in with role selection, a Home for each role, change threads (sub request → GC/CM proposal → architect → owner), the project record, contracts you can read in full, schedule and delay, activity log. Visibility follows the contract chain. The delay check inserts a change into the latest schedule update, reruns the critical path and prices only the days the finish date moves, at the contract's daily rate (`demo4/`, `assets/delay.js`).

The agent was evaluated on **173 real RFIs** from six public projects (State of Maine, Illinois Capital Development Board, Roosevelt Island Operating Corporation), each with the answer the agency published. Results: [RFI Lab](#the-rfi-lab-agent-runs) and `data/real/results/summary.json`. Everything for Demo 4: [/research/demo4/](https://info492-team6.vercel.app/research/demo4/).

## Demo 5: One model (gemma4:12b), tested on new real RFIs
**Why gemma4:12b.** In Demo 4 it had the most trustworthy drafts: 90% of its quotes were found word for word and 92% of its answers were fully backed by their quotes, and it handed the question to a person in 67% of the cases where the real answer needed new information (llama3.1:8b: 33%). The trade-off: it cites less often and is the slowest.

**The test.** Same prompt, search and scoring as Demo 4, on real RFIs it had never seen, from nine more public projects (State of Maine BGS #3637, #3388, #2442; McHenry County College #24-032, #24-013; Illinois CDB Stevenson Yard, Illinois Beach, Elgin power plant, NIU boilers). Every other AI step in the product (PDF reader, contract term reader, delay drafter, record drafter) was re-run on gemma4:12b against the Demo 3–4 answer keys.

**Results on 239 new real RFIs** (`data/real/set2/results/summary.json`):

| Measure, gemma4:12b | Demo 4 (55 RFIs) | Demo 5 (239 new RFIs) |
|---|---|---|
| Quotes found word for word | 90% | 89% |
| Answers fully backed by their quotes | 92% | 86% |
| Handed to a person when the answer needed new information | 67% of 9 | 85% of 34 |
| Yes/no: right / wrong / no call | 5 / 2 / 8 of 15 | 9 / 8 / 35 of 52 (always "no" matches 67%) |
| Median seconds per RFI (GitHub, 4 CPUs, no GPU) | 148 | 278 |

Trust held up on new data; deciding did not. Every yes/no call stays with a person. Illinois Beach stopped at 45 of 60 RFIs when its machine hit GitHub's 6-hour limit; the three large Illinois projects were capped at their first 60 RFIs.

Other AI steps on gemma4:12b (synthetic test data, vs llama3.1:8b): PDF reader 120 of 121 fields (121); record drafter right cause 13 of 15 on held-out change orders with numbers removed (9 of 15), 36 of 36 on the dev set (30). The online product's saved drafts now come from gemma4:12b. Delay drafter: days of delay exactly right on 3 of 5 held-out change orders (llama3.1:8b: 2 of 5) and 10 of 10 on dev; the product's saved delay drafts now come from gemma4. **Contract term reader: gemma4 failed.** Every one of its three readings of contract B was invalid output (cut off or repeating, even with a retry), and on the held-out contract it got 11 of 15 terms right (llama3.1:8b: 12 of 15). So contract reading is the one step that stays on llama3.1:8b (`CONTRACT_MODEL`).

Two fixes made during Demo 5: gemma4 is a "thinking" model, so every call now sets `think: false` (otherwise its answer lands outside the reply); and the scorer now checks a quote against every document piece sharing its id (two sections with the same label in one spec book shared an id). Demo 4's compared numbers did not change.

| Step | Command |
|---|---|
| Download the new public records | `python3 tools/real/fetch.py 2` (or Actions → "Fetch public records", set 2) |
| Extract RFIs, answers and document pieces | `python3 tools/real/extract_set2.py` |
| Run gemma4:12b | `REAL_BASE=data/real/set2 python3 tools/real/rfi_eval.py --model gemma4:12b` |
| Score | `REAL_BASE=data/real/set2 python3 tools/real/score.py` |
| On GitHub's free machines | Actions → "Real RFI evaluation", base `data/real/set2`, models `["gemma4:12b"]` |

## The RFI Lab (Agent runs)
Our RFI Lab is the app's **07 Agent runs** page: [/app/#runs](https://info492-team6.vercel.app/app/#runs) (Demo 5) and [/app/#runs-4](https://info492-team6.vercel.app/app/#runs-4) (Demo 4). It shows:
- the scores against a no-AI baseline (always answering "no", or the top search result),
- every RFI side by side: the contractor's question, the agency's official answer, and the agent's draft with its quotes marked green (found word for word in the documents) or red (not found).

How it works: `tools/real/rfi_eval.py` searches the project's own contract and spec documents (keyword search plus the qwen3-embedding:0.6b model, fused by rank, 6 excerpts), asks the model for JSON (decision, answer, quotes, needs a person, route), and saves what it was shown. `tools/real/score.py` checks every quote word for word, flags made-up excerpt ids, and compares the draft with the official answer. Sources and extraction notes: [`data/real/README.md`](data/real/README.md).

## Hosted systems: what runs where
Nothing runs continuously on a cloud server, and no AI runs in the cloud.

| System | Where | Runs | Notes |
|---|---|---|---|
| Website and product (static pages) | Vercel, from `main` | Always on | Deploys on every push. Online, the AI parts show **saved runs**; nothing is sent to an AI provider |
| Database for real projects | Supabase (free tier) | Always on | `supabase/migrations/0003_platform.sql`, row-level security. The site only gets the public anon key (`api/config.js`); the service key is never used |
| Model runs and tests | GitHub Actions (free runners: 4 CPUs, 16 GB, no GPU) | On demand only | `.github/workflows/`: real RFI evaluation, scoring, fetch, PDF reader, contract and delay tests, record drafter. Each run commits its results |
| Live AI on a laptop | `demo3/serve_local.py` with Ollama | When someone runs it | Runs the AI steps on your own machine: gemma4:12b, except contract term reading on llama3.1:8b. Tested on a MacBook Pro M2, 16 GB |

## Code
| Folder | What |
|---|---|
| `demo1/` – `demo3/` | Each demo's code, data, prompts, results and tests |
| `demo4/` | Contract term reader, delay (fragnet) drafter, schedule data, answer keys, and their tests |
| `app/`, `assets/` | The product. `platform.js` (sample/live mode), `views-platform.js` (screens), `rules.js` (who sees what), `demo-db.js` (in-browser database stand-in), `checks.js`, `contract.js`, `schedule.js`, `delay.js` (computed checks), `app.js` (routing, quick check), `views-time.js` (schedule and delay), `guide.js` (sign-in with role selection, guide panel), `views-runs.js` (RFI Lab) |
| `record/` | The synthetic project record and the record drafter (`draft.py`, `draft_test.py`) |
| `tools/real/` | Real-data pipeline: `fetch.py`, `extract.py` (Demo 4), `extract_set2.py` (Demo 5), `rfi_eval.py`, `score.py` |
| `tools/` | Tests and page builders (`build_research_pages.py` builds `/research/personas/`, `/feedback/`, `/demo4/`, `/demo5/`) |
| `supabase/` | Database migration and tests |
| `index.html`, `research/`, `thesis/`, `demos/`, `demo1/`–`demo3/`, `log/`, `sources/` | Site pages |

## Data
| Data | Real or synthetic | Where |
|---|---|---|
| Demo 4 RFIs: 173 RFIs with official answers, 6 projects, 67 source PDFs with SHA-256 checksums | **Real**, public records | `data/real/` (`sources.json`, `manifest.json`, `rfis.json`, `docs/`, `results/`) |
| Demo 5 RFIs: 9 more projects, 24 source files with checksums | **Real**, public records | `data/real/set2/`, `data/real/sources_set2.json`, `data/real/manifest_set2.json` |
| Contracts, change proposals, schedule, sample PDFs, the sample project | Synthetic, written by the team with AI assistance, modeled on public audit findings; PDFs stamped "SYNTHETIC" | `demo1/data`, `demo2/data`, `demo3/data`, `demo4/data`, `record/`, `app/samples/` |

## Prompts
| Step | Prompt |
|---|---|
| Demo 1 rules extractor | `demo1/prompts/extract_system.txt`, `extract_user.txt` |
| Demo 2 change classifier | `demo2/prompts/classify_system.txt`, `classify_user.txt` |
| Demo 3 role agents | `demo3/prompts/shared_system.txt`, `role_sub.txt`, `role_gc.txt`, `role_architect.txt`, `role_owner.txt`, `user.txt` |
| RFI responder (Demos 4–5) | `SYSTEM` in `tools/real/rfi_eval.py`; also saved inside every results file (`system_prompt`) |
| PDF reader, contract reader, delay drafter, record drafter | In `demo3/extract.py`, `demo4/contract_extract.py`, `demo4/fragnet_draft.py`, `record/draft.py` |

## Dependencies
- Python 3.11+: `pip install -r requirements.txt` (pdfplumber, playwright, reportlab); each demo also has its own `requirements.txt`.
- `pdftotext` (poppler-utils), Node.js 18+ for the browser-logic tests.
- [Ollama](https://ollama.com) for free local models: `ollama pull gemma4:12b` and `ollama pull qwen3-embedding:0.6b`. Demos 1–2 used the Claude API (cached responses are committed, so reruns cost nothing).
- No API key is needed for anything from Demo 3 on.

## Interviews
Summaries of every stakeholder round, by role only: [`docs/interviews.md`](docs/interviews.md). Round by round, with what we changed: [/research/feedback/](https://info492-team6.vercel.app/research/feedback/). Full recordings and transcripts stay with the team.

## Run it
```bash
ollama pull gemma4:12b
ollama pull llama3.1:8b              # contract term reading only
python3 demo3/serve_local.py          # site at http://localhost:8000/ with live AI on your machine
```
Without Ollama, open the live site; it uses saved runs.

## Tests
```bash
python3 demo3/tests/test_demo3.py     # offline tests
node tools/parity.js                  # browser checks match Python on all 36 test proposals
node tools/contract_parity.js         # contract term reading, 3 contracts
node tools/schedule_test.js           # schedule import and CPM, 143 checks
node tools/delay_test.js              # delay analysis vs answer key, 20 change orders
node tools/tia_crosscheck.js          # time impact analysis cross-check, 57 checks
node tools/rules_test.js              # who sees what, in the browser stand-in, 27 checks
node tools/platform_test.js           # flow-down gaps, cost per day, roll-ups, visibility, 107 checks
bash tools/db_test.sh                 # the same visibility scenario on a real Postgres with the migration
python3 tools/guide_test.py           # all four sample guides end to end, in Chrome (serve the site on :8765 first)
python3 tools/home_test.py            # each role's Home: numbers match what it may see, no leaks
python3 tools/nav_audit.py            # every page, link and app screen for all four parties (~40 min)
```

## Database (Supabase)
Run `supabase/migrations/0003_platform.sql` once in the Supabase SQL Editor. It drops the tables from earlier versions and creates everything, so it is safe to re-run.

## Not built
- Real email and text alerts (the app shows in-app alerts).
- Procore and Newforma connections (stubs only).
- AI that runs online for every user. Today: saved runs online, live AI on a laptop with Ollama.

## Contribution statements
`[student name], [section], [contribution]`

- Sriharshith Paruchuri, INFO 492 C, built and deployed ClauseStream (landing page, role sign-in, role dashboards, shared change record, contract reader, RFI Lab) and the real-data evaluation for Demos 4 and 5 (public record download, RFI extraction, model runs on GitHub, code scoring).
- Nithika Yechuri, INFO 492 C, *to be completed by Nithika*
- Yousuf Shaik, INFO 492 C, *to be completed by Yousuf*
