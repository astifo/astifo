# Maintaining Astifo

The public [astifo/astifo](https://github.com/astifo/astifo) repository exists, and Actions is enabled. Publish these files on main to start. The included workflow requests contents write for this job. Keep the default token read-only. If a branch rule blocks bot commits, use a reviewed change through your normal branch process. The profile views badge uses [Komarev](https://github.com/antonkomarev/github-profile-views-counter). It approximates image loads, including cached requests and bots, and does not identify individual visitors. Other artwork is local.

1. In Actions → Refresh profile → Run workflow, choose main. The first push of the workflow also triggers a run. The separate Profile timer calls the same job.
2. Check the job log, README and generated files in assets. An unchanged run skips the commit. A failure leaves the last published files in place. Scheduled runs are at minutes 17 and 47 every hour (UTC, subject to GitHub schedule delays). A public repository's schedule can be disabled after extended inactivity.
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

Automatic order is pins, featured topic, then newest push, filling three places or more if pinned. Only public, unarchived originals are eligible. New entries without a detected language need a pin or featured topic unless already described under projects.

The calendar shows the full GitHub contribution calendar. Streaks count consecutive calendar days with contributions over the last 365 days through the latest GitHub day, including today. If today's count is zero the current streak reads zero. Active days count all nonzero days in that window. The pilot traces a decorative path across the calendar. Reduced motion disables the trail, blinking, glow changes and glitch. GitHub supports the banner as a collapsible menu. It does not run commands.

The workbench uses detected languages and graph dependencies alongside additional_stack. Logo paths come from [Simple Icons](https://github.com/simple-icons/simple-icons) under [CC0](https://github.com/simple-icons/simple-icons/blob/develop/LICENSE.md). NetworkX, PyG and PyVis use custom graph symbols. Logos belong to their respective owners.

The inline map animates automatically. GitHub does not pass cursor coordinates to embedded images. The earlier standalone game in docs is independent of the profile. In the README, tap the banner to reveal the terminal, then tap again to close. The scout shows a fixed hand in the README and changes on the daily refresh. Only a winning pick reveals the introduction. The Shuffle link opens docs/intro.html, which picks a new hand on every visit. The terminal replays every 20 seconds.

The fixed artwork in scripts/lettering.json uses outlines for the motto in [Rubik Glitch](https://fonts.google.com/specimen/Rubik+Glitch), the banner alias in Chiller, and the personal signature in [Hugh is Life Personal Use by Billy Argel](https://www.1001fonts.com/hugh-is-life-personal-use-font.html). No font files are required at runtime.

The custom SVG panels embed a Latin subset of [Roboto](https://github.com/google/fonts/tree/main/ofl/roboto) with its [OFL license](scripts/Roboto-OFL.txt). Native Markdown and disclosure labels use GitHub’s system font.

## Automatic updates

[Profile timer](https://github.com/astifo/astifo/actions/workflows/calendar-clock.yml) owns the schedule. Check runs with event schedule to distinguish automatic refreshes from pushes and manual tests. Re-enable Profile timer after prolonged inactivity if needed.

Refresh profile runs at minutes 17 and 47 every hour (UTC, subject to GitHub schedule delays), on relevant pushes and on manual dispatch. The public contribution calendar drives the trail and streaks. Follow the trace takes pinned projects first, then projects with the featured topic, then recent pushes. The workbench counts languages across eligible public projects, including those outside the featured three. Forks, archived projects, templates, hidden repositories and private work stay out. Pin or feature a project to include it before GitHub identifies a language. Additional tools merge into their groups.

## New repositories

The local new_repo.py helper uses GitHub CLI as astifo. Run python scripts/new_repo.py preview to inspect pending repositories, or use apply to initialize them. The initial baseline records existing repository IDs in ignored local storage. Keep this file on the automation machine. The helper skips forks, mirrors, archived projects and templates. It preserves existing instructions and README text. Conflicts require review. It never executes project code or copies project data into this repository.
