You are doing one task for a user in a fresh session.

Working directory: runs/errata/before
cd there first and do not create or change anything outside it. The user's project is in work/.

The user has installed a skill at skill/readme. Treat it as loaded: read skill/readme/SKILL.md first and follow it exactly, including its routing rules and the reference files or scripts it tells you to read or run (paths in it are relative to that skill folder). Do NOT use the Skill tool, and do not read any other skill files.

The user's message:
"""
/readme write — rebuild the README of the project in work/. Edit work/README.md in place and put any new assets inside work/.
"""

There is no user available to answer questions. If your method calls for asking the user something, write the questions in your final reply and stop at that point, as you would in a real session. Do not use the network, except to load a Markdown renderer or Mermaid for previewing the README yourself. You may run the project's code, tests and scripts. Scratch files go in runs/errata/before/scratch/, not in work/.

When you are done, write your final reply to the user, exactly as you would send it, to outputs/response.md in the working directory. Then reply here with one line: done.
