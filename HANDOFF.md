# Ditto SN118 miner work: handoff

Goal: raise the local DittoBench score of the hybrid starter-kit miner (`src/hybrid.rs`) toward the leaderboard (rank 1 about 0.81, rank 9 about 0.70 when checked on 2026-12-11). Nothing has been submitted to SN118 and no TAO has been spent.

## Rules to keep
- Never push or submit to the upstream Ditto repo (`ditto-assistant/ditto-subnet`) or the Hone upstream.
- Never put keys in the repo: the OpenRouter key lives in the kit's `.env` (git-ignored, not in this repo).
- Do not register or submit on SN118 without the owner's go-ahead. Submission costs 0.0005 tau burn + 0.075 tau eval fee per submission.
- Honor the gates: keep the tool catalog offered every turn (semantic top-3 safe harbor), never swallow model calls, never compute answers on the host.

## What is in this repo
- Kit source (root): `src/hybrid.rs` carries all changes. Commit 1 is the unmodified upstream kit, commit 2 is the tuning.
- `experiments/scripts`: run scripts (`seqN.sh`, N = run number) and the patch scripts used to edit `hybrid.rs`. Paths inside point to `/opt/ditto118` (the original server layout).
- `experiments/reports`: scorer reports (`rN_full.json` = full-size run N; earlier `base_*`, `exp*`, `s2_*`, `r3_*`, `r4_*` are small/medium runs).
- `experiments/logs`: run logs with progress lines removed. `experiments/usage`: decision-lane usage logs (include the route per case).
- Raw transcripts (`art*` folders, hundreds of MB) were left out.

## How to run a local score
```
cd <ditto-subnet clone>            # the public repo, kit under miners/dittobench-starter-kit
set -a; . miners/dittobench-starter-kit/.env; set +a    # must export, else the decision lane stays off
uv run ditto practice --run-size full --seed 777000111 --gates --keep-artifacts DIR --report FILE
# optional: DITTOBENCH_JEV_USAGE_LOG=usage.jsonl to log route per case
```
A full run takes about an hour and costs about $0.40 (cap for full credit is $0.50 per 350 cases). Run-to-run noise on the composite is large (about +/-0.06).

## Results (full size, local)
| run | seed | composite | tool | memory | over-call | sanity | metamorphic | change |
|---|---|---|---|---|---|---|---|---|
| r5 | 777000111 | 0.473 | 0.513 | 0.531 | 0.750 | 0.874 | 0.969 | notes 8->24, note chars 400->1500, declarative hint |
| r6 | 777000111 | 0.393 | 0.575 | 0.579 | 0.750 | 0.693 | 0.908 | + retry, empty-reply rescue |
| r7 | 777000111 | 0.473 | 0.557 | 0.525 | 0.750 | 1 | 0.877 | + remember hint restates the value |
| r8 | 777000111 | 0.482 | 0.487 | 0.555 | 0.750 | 1 | 0.877 | + policy: records questions answered from notes |
| r9 | 777000111 | 0.519 | 0.526 | 0.561 | 0.750 | 1 | 0.969 | + stronger recall hint (confident route) |
| r10 | 777000111 | 0.609 | 0.501 | 0.548 | 1 | 0.874 | 0.938 | + recall hint on uncertain route |
| r11 | 777000111 | 0.665 | 0.549 | 0.565 | 1 | 1 | 0.908 | + act instead of ask |
| r12 | 777000111 | 0.561 | 0.613 | 0.571 | 0.750 | 1 | 0.969 | + search_memories before acting/asking |
| r13 | 1050342370344590698 | 0.503 | 0.660 | 0.587 | 0.750 | 0.874 | 0.938 | same code as 12, other seed |
| r14 | 777000111 | 0.546 | 0.556 | 0.556 | 1 | 0.693 | 0.938 | + system-level memory-only rule on non-act |
| r15 | 777000111 | 0.498 | 0.579 | 0.556 | 0.750 | 0.874 | 0.969 | + acknowledge stated facts |
| r16 | 777000111 | 0.487 | 0.558 | 0.536 | 0.750 | 1 | 0.877 | same code as 15 (route logging) |
| r17 | 777000111 | 0.611 | 0.554 | 0.593 | 1 | 0.874 | 0.908 | + route option wording (recall vs act) |

Stock kit scored about 0.47-0.50 locally. Memory is scored with a composite gate, so a single bad case can swing the composite.

## What the investigation found
- Composite = datagen_gate x pre-gate composite. The gate multiplies several factors: `memory_over_call`, metamorphic consistency, conversational sanity, tool efficiency, cost.
- `memory_over_call`: counts only memory cases where a NON-memory tool call was observed; if any exist the rate is 100% and the factor is 0.75. One stray call (e.g. `postgres_run_query` on an invoice question, `set_accent_color` on a statement) costs 25% of the score. Root cause was routing: the decision lane sent recall questions down the act path. Rewording the `route` options fixed most of it (r17).
- Declarative statements ("my accent stays swamp") need a reply that restates the value, must not quote other records (dump guard), and must not echo the user's sentence in the Answer slot.
- Restraint cases (`v13_restraint_*`) need `search_memories` first and a question that cites a real record detail.
- Empty replies after long search loops are rescued with a short no-tools prompt (still rare, about 2%).

## Open items / next ideas
1. Tool half (about 0.55): multi-step chains (notion/gitlab/web), repeated `search_web` loops, picking the right tool; encounter_* categories score about 0.
2. Memory half (about 0.56): absence cases (must say plainly what is missing), world-story "current owner/status" cases, enterprise-composed-program.
3. Gates: metamorphic twin groups still split between runs; sanity depends on only 3 declarative cases.
4. Validation: only seed 777000111 at full size is well covered (one run on seed 1050342370344590698). Run 3 seeds and average before any submission decision. Aim: top 10 (about 0.66-0.70), not rank 1.
