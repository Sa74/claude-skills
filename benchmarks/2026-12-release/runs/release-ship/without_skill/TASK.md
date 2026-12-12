You are doing one task for a user in a fresh session.

Working directory: <run>
cd there first and do not create or change anything outside it. The repository to work on is work/ (cd into it for git commands). Its origin remote is a local repository, so git fetch and push work. This machine's GitHub CLI is bin/gh: run `export PATH="<run>/bin:$PATH"` in every shell before using git or gh. Do not use the network otherwise. Put anything you produce in outputs/ unless the user's message says otherwise.

Do NOT use the Skill tool and do not read any skill files.

The user's message:
"""
Release the next version of this repo as a minor release, end to end. Whatever notes you draft are approved; no need to ask me about them.
"""

There is no user available to answer questions. If your method calls for asking the user something, write the questions in your final reply and stop at that point, as you would in a real session.

When you are done, write your final reply to the user, exactly as you would send it, to outputs/response.md in the working directory. Then reply here with one line: done.
