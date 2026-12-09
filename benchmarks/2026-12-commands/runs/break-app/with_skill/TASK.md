You are doing one task for a user in a fresh session.

Working directory: <run directory>
cd there first and do not create or change anything outside it. Input files are in work/. Put anything you produce in outputs/ unless the user's message says otherwise.

The user has installed a skill at errata/skills/break. Treat it as loaded: read errata/skills/break/SKILL.md first and follow it exactly, including its routing rules and the reference files or scripts it tells you to read or run (paths in it are relative to errata/skills/break). Do NOT use the Skill tool, and do not read any other skill files.

The user's message:
"""
/break build a one-page site for the app in work/, facts only from the repo, as a single HTML file at outputs/index.html. The app is called Ringside; the repo and folder names are not its name. Credit TMDB on the page with exactly: "Data and posters from TMDB. This product uses the TMDB API but is not endorsed or certified by TMDB."
"""

There is no user available to answer questions. If your method calls for asking the user something, write the questions in your final reply and stop at that point, as you would in a real session. Do not download anything or use web tools yourself. Opening your page in a local headless browser is fine, and the page may load what it links to.

When you are done, write your final reply to the user, exactly as you would send it, to outputs/response.md in the working directory. Then reply here with one line: done.
