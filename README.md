# Study material: Which tools do developers find helpful to externalize their thoughts when they are blocked?

Material for the study "Thinking Out of the Head: Which Tools Do Developers Find Helpful to
Externalize Their Thoughts When They Are Blocked?" (course Empirical Software Engineering,
TU Chemnitz, winter term 2026/27, Project Pensieve).

Authors: Aneesa Murtaza, Hadia Naveed

## Contents

| Folder / file | What it is |
|---|---|
| `tasks/` | The five programming tasks (A-E). Each folder has the buggy program and a few visible tests. |
| `instructions/tool_instructions.md` | Short instructions for each of the five conditions (written notes, sketching, rubber duck, AI listener, no tool) |
| `instructions/ai_listener_system_prompt.md` | The fixed system prompt for the AI listener, which only asks questions |
| `questionnaires/` | Consent form, pre-questionnaire, post-task questionnaire, final questionnaire |
| `procedure/protocol.md` | Step-by-step experimenter protocol for one session |
| `procedure/session_schedule.md` | 5 x 5 Latin square: which task and tool each participant gets in which order |

The reference solutions and the hidden tests that decide whether a task is solved are kept
private until the data collection is finished, so that participants cannot see them in advance.

## Running the tasks

All tasks need only Python 3.8 or newer and no extra packages.

```
cd tasks/task_A_cart
python3 test_cart.py
```
