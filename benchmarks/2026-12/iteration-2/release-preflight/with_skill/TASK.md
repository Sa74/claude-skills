You are doing one task for a user in a fresh session.

Working directory: <bench>/iteration-2/release-preflight/with_skill
cd there first and do not create or change anything outside it. The repository to work on is work/ (cd into it for git commands). It has no GitHub remote, so gh and network commands will fail; treat any such failure as the real result and report it. Put anything you produce in outputs/ unless the user's message says otherwise.

The user has installed a skill at <repo>/skills/release. Treat it as loaded: read <repo>/skills/release/SKILL.md first and follow it exactly, including its routing rules and the reference files or scripts it tells you to read or run (paths in it are relative to <repo>/skills/release). Do NOT use the Skill tool, and do not read any other skill files.

The user's message:
"""
/release preflight
"""

There is no user available to answer questions. If your method calls for asking the user something, write the questions in your final reply and stop at that point, as you would in a real session. Do not use the network.

When you are done, write your final reply to the user, exactly as you would send it, to outputs/response.md in the working directory. Then reply here with one line: done.
