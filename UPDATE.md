# Maintaining Astifo

The public [astifo/astifo](https://github.com/astifo/astifo) repository exists, and Actions is enabled. Publish these files on main to start. The included workflow requests contents write for this job. Keep the default token read-only. If a branch rule blocks bot commits, use a reviewed change through your normal branch process. The profile views badge uses [Komarev](https://github.com/antonkomarev/github-profile-views-counter). It approximates image loads, including cached requests and bots, and does not identify individual visitors. Other artwork is local.

1. In Actions → Refresh profile → Run workflow, choose main. The first push of the workflow also triggers a run. There is only one workflow.
2. Check the job log, README and generated files in assets. An unchanged run skips the commit. A failure leaves the last published files in place. Scheduled runs are daily at 03:23 UTC. A public repository's schedule can be disabled after extended inactivity.
3. Open [the profile](https://github.com/astifo) in both appearances, test the project links, click the banner twice to open and close the terminal and try a phone. Image caches may lag. Optionally pin GraphVerse and Malware_Analysis through Customize your pins. The README pin list is independent. Suggested bio is “0ff5cr!pt · Ethical hacker · Windows forensics & behavior graphs”. Optional status is “Following the next edge.”
4. To preview locally, use Python 3.10+ with authenticated GitHub CLI and run `python scripts/build.py`. Review the diff. Generated files are overwritten.

## Update in 60 seconds

Edit [profile.config.json](profile.config.json) on main, change a value inside the quotes, commit, then check Actions. Use only public text. All examples below illustrate format. They are not new biographical claims. Empty personal fields disappear. Copy LinkedIn text manually. No scraping or automatic synchronization.

| Field | Example and placement |
|---|---|
| theme | "orbit", "shell" or "echo" selects the root and keeps all three designs current in variants. Echo is the purple signature design. |
| role, about | "Ethical hacker" and "I turn traces into graphs." set the title and intro. |
| stack | {"Code":["Python","C++"],"Graphs":["NetworkX"]} replaces all groups. {} restores automatic groups. |
| additional_stack | {"Web":["React"]} adds manual tools alongside the automatic groups. Only public GitHub data is queried. |
| now, learning | "Revisiting GraphVerse" adds a current focus. "Graph classification" adds a learning line. |
| pin, hide | ["Malware_Analysis","graph_conversion"] orders projects first. ["RoguePlanet"] excludes a project from automatic selection. Do not pin and hide the same name. |
| projects | {"graph_conversion":{"title":"GraphVerse","blurb":"Explore a Windows snapshot."}} customizes the label and sentence. Keys match repository case. |
| email | "hello.astifo@gmail.com" sets the mail button. |
| linkedin.url | "https://www.linkedin.com/in/rajeshb-astifo/" sets the LinkedIn button destination. |
| linkedin.headline, linkedin.about | "Ethical hacker", "I work with host telemetry." override role and about when set. |
| linkedin.experience, linkedin.education | "Role · Organization · Dates", "Course · School · Year" appear below the terminal. |
| linkedin.skills, linkedin.certifications, linkedin.projects | "Python", "Credential · Issuer · Year", "[Project](https://example.org)" add separate rows below the terminal. |
| hobbies, music, games | "Photography", "Ambient", "Chess" add personal rows. |
| quotes, philosophy, humor | "Hack Never Says Me Bye", "Follow the evidence", "One last commit." supply visible text. For humor write the actual line. |
| goal | "Open to research collaborations" adds a public goal. |
| links | {"Portfolio":"https://example.org","X":"https://x.com/example","Email":"mailto:me@example.org","Blog":"https://example.org/blog"} adds links beside the role. |

Automatic order is pins, featured topic, then newest push, filling three places or more if pinned. Only public, unarchived originals are eligible. Zero-size entries need a pin or featured topic.

The calendar shows 26 weeks. Streaks count consecutive calendar days with contributions over the last 365 days through the latest GitHub day, including today. If today's count is zero the current streak reads zero. Active days count all nonzero days in that window. The pilot traces a decorative path across the calendar. Reduced motion disables the trail, blinking, glow changes and glitch. GitHub supports the banner as a collapsible menu. It does not run commands.

The workbench uses detected languages and graph dependencies alongside additional_stack. Logo paths come from [Simple Icons](https://github.com/simple-icons/simple-icons) under [CC0](https://github.com/simple-icons/simple-icons/blob/develop/LICENSE.md). NetworkX, PyG and PyVis use custom graph symbols. Logos belong to their respective owners.

Scout chase runs on GitHub Pages from main /docs. The README uses the automatic patrol and links to the game. Its local board.svg provides a fallback and the page reads the latest public activity SVG for tile colors. Move the pointer, drag, or press arrow keys over the board to play. Escape returns to patrol. A reduced-motion preference starts the game paused.
