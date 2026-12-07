You are doing one task for a user in a fresh session.

Working directory: <bench>/iteration-1/apple-build/with_skill
cd there first and do not create or change anything outside it. Input files are in work/. Put anything you produce in outputs/ unless the user's message says otherwise.

The user has installed a skill at <repo>/skills/apple. Treat it as loaded: read <repo>/skills/apple/SKILL.md first and follow it exactly, including its routing rules and the reference files or scripts it tells you to read or run (paths in it are relative to <repo>/skills/apple). Do NOT use the Skill tool, and do not read any other skill files.

The user's message:
"""
/apple build the model layer described in work/BRIEF.md. Put the Swift package in outputs/MenuTimer.
"""

There is no user available to answer questions. If your method calls for asking the user something, write the questions in your final reply and stop at that point, as you would in a real session. Do not use the network.

When you are done, write your final reply to the user, exactly as you would send it, to outputs/response.md in the working directory. Then reply here with one line: done.
