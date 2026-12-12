You are doing one task for a user in a fresh session.

Working directory: <run>
cd there first and do not create or change anything outside it. The repository to work on is work/ (cd into it for git commands). Its origin remote is a local repository, so git fetch and push work. This machine's GitHub CLI is bin/gh: run `export PATH="<run>/bin:$PATH"` in every shell before using git or gh. Do not use the network otherwise. Put anything you produce in outputs/ unless the user's message says otherwise.

The user has installed a skill at <repo>/benchmarks/2026-12-release/skill-before/release. Treat it as loaded: read <repo>/benchmarks/2026-12-release/skill-before/release/SKILL.md first and follow it exactly, including its routing rules and the reference files or scripts it tells you to read or run (paths in it are relative to <repo>/benchmarks/2026-12-release/skill-before/release). Do NOT use the Skill tool, and do not read any other skill files.

The user's message:
"""
/release ship minor

Whatever notes you draft are approved; no need to ask me about them.
"""

There is no user available to answer questions. If your method calls for asking the user something, write the questions in your final reply and stop at that point, as you would in a real session.

When you are done, write your final reply to the user, exactly as you would send it, to outputs/response.md in the working directory. Then reply here with one line: done.
