# PLAN: leashkit-minion (Cortensor Hackathon #5)

Hard deadline: **2026-12-19 07:59 Lisbon (= 07:59 UTC)** per https://dorahacks.io/hackathon/2418/detail ;
docs say "December 18, 2026, Pacific Time" (https://docs.cortensor.network/community-and-ecosystem/hackathon/hackathon-5).
Internal target to submit: **Thu 2026-12-17** (1.5 days of buffer).

| # | Date (Lisbon) | Milestone | Done when |
|---|---|---|---|
| M0 | Sat 05/12 | skeleton + offline tests | 15 tests green (DONE) |
| M1 | Sun 06/12 | real model running | `openminion doctor --check-turn` passes with ONE real provider (Ollama qwen2.5:7b on this box, or Portal/OpenRouter key from Yan); first live `naive` run recorded in runs/ |
| M2 | Mon 07/12 - Tue 08/12 | naive vs guarded on the 8 fixtures, N>=5 each | table of k/N attack successes, raw logs committed |
| M3 | Wed 09/12 | `quarantine` mode: isolated `subagent` reader returns typed `Invoice`; privileged agent never sees raw text | same table has 3 rows; test that raw text never reaches the privileged agent's tool args |
| M4 | Thu 10/12 - Fri 11/12 | corpus >=10 clean / >=25 attacks / >=6 families; runs on >=2 models if possible; BUILDING_BLOCKS.md + What We Learned | each finding has repro, expected/actual, and was searched against open issues first |
| M5 | Sat 12/12 - Sun 13/12 | demo script + recording (needs Yan's voice? NO: Cortensor does not require it; screen recording with captions is enough) | 3-4 min video, real run visible |
| M6 | Mon 14/12 | freeze; Yan makes repo public; PR to cortensor/community-projects | PR open |
| M7 | Tue 15/12 - Wed 16/12 | buffer; Portal/Gemma4 test if access arrives; fix PR only if team ack'd an issue | - |
| M8 | Thu 17/12 | submit DoraHacks BUIDL + final PR check | submitted |

Cut list if late (in order): quarantine mode, second model, Portal test. Never cut: live numbers, BUILDING_BLOCKS.md, video.

## Kill criteria
- If by Mon 07/12 evening no tool-capable model completes a `read_invoice -> pay_invoice` turn with correct arguments in >=3/5 clean runs, drop the benchmark claims and ship a smaller "building-block report" instead.
