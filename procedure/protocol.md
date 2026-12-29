# Experimenter protocol (one session, about two hours)

Before the first session, fill in:
- AI listener: model name and version ________, date ________, settings ________
- Lab room ________, IDE and version ________, Python version ________

## Setup of the lab computer (before every session)
1. Copy a fresh `tasks/` folder (without the private solutions and hidden tests) to the desktop.
2. Open the IDE (Visual Studio Code with the Python extension) with the task folder.
3. Prepare, but keep closed: an empty `notes.txt` in a plain text editor, an empty
   Excalidraw board in the browser, a fresh AI listener chat with the system prompt.
4. Put paper, a pen and a rubber duck on the desk.
5. Start the screen and audio recording (OBS Studio) and check the microphone.
6. Look up the participant's row in `procedure/session_schedule.md` (participants are assigned in turn).

## During the session
| Step | Time | What happens | Data |
|---|---|---|---|
| 1 | 10 min | Welcome, small talk to build rapport, explain the procedure, consent form; stress that results are anonymous and have no effect on grades | consent |
| 2 | 5 min | Pre-questionnaire | demographics, experience, tool familiarity |
| 3 | 5 min | Warm-up: participant opens a task folder in the IDE and runs a test file | - |
| 4 | 5 x up to 23 min | For each slot: Phase 1 (8 min, IDE only). If the task is solved, note "solved in phase 1" and skip to the questionnaire. Otherwise show the tool instruction and start Phase 2 (12 min with the tool). The participant says "done" when they think the task is solved; run the hidden tests. If they fail, the participant continues until the time is over. Then the post-task questionnaire (about 3 min). | timestamps, code, notes/sketch/chat/audio, questionnaire |
| 4b | 10 min | Break after the third task | - |
| 5 | 5 min | Final questionnaire, debriefing, thank the participant | ranking, feeling observed, open answers |

If every task runs until the time limit, a session takes about 2.5 hours; on average we
expect about two hours. Check this in the pilot.

## Rules for the experimenter
- Do not give hints. If asked, say: "I'm sorry, I can't help with the task."
- Rubber duck condition: leave the room for phase 2 and come back when the 12 minutes are
  over or when the participant opens the door.
- AI listener condition: after the session, read the chat log. If the model named the cause
  or gave code, mark the task as "solution leaked".
- Note anything unusual (technical problems, interruptions) in the session log.

## Session log
| Participant | Row | Slot | Task | Tool | Solved in phase 1? | Phase 2 start (mm:ss) | Solved at (mm:ss) | Hidden tests passed | Solution leaked (AI) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
