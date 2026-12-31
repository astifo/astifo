# Maintaining Astifo

Cloudflare serves the live calendar, streaks, project highlights and tool icons. GitHub Actions checks the profile with read-only permissions. Neither job pushes generated files. The [profile views badge](https://github.com/antonkomarev/github-profile-views-counter) approximates image loads.

1. Run **Refresh profile** on main to verify generation and image availability. This check cannot force a Cloudflare refresh.
2. Open the profile in both themes. Check the terminal, links and games. GitHub's image proxy may cache older images.
3. To change permanent text, edit the config, run `python scripts/build.py` using Python 3.10+ and authenticated GitHub CLI, then review the README and artwork before committing intended changes. The files in assets and variants are local snapshots.

## Problem and scope

The profile introduces Rajesh B and his work. It needs fresh activity graphics without adding half-hourly commits to the profile history.

## Features, implementation and technology stack

| Capability | Technology and source | Behavior |
| --- | --- | --- |
| Identity | profile.config.json, scripts/build.py and scripts/art.py | Produces the profile README and themed SVG artwork. |
| Interaction | GitHub Pages | Hosts pointer interaction and a randomized introduction game. |
| Activity | Cloudflare scheduled images and scripts/check_images.py | Supplies light and dark calendar, tools and trace images. |

### Workflow

```mermaid
flowchart LR
    A["Edit profile config"] --> B["Build preview"] --> C["Review artwork"] --> D["Publish intentional changes"]
```

### Usage and verification

Use the maintenance steps below. Run python scripts/check_images.py and compare UTC timestamps across two half-hour boundaries. Check both themes, links and the Pages experience.

### Limitations and next steps

Both themes mark today with an outlined square and arrow. The date rolls over at 00:00 Asia/Kolkata (18:30 UTC). If GitHub is one day behind, the marker can advance without adding contributions. The image cache expires at the day boundary. Reload an open tab to request a new image.

The README runs no JavaScript. Image caches and scheduler delays can affect when updates appear. GitHub Actions logs alone do not measure the image refresh cadence.

After a theme change check the mobile layout, contrast and static fallback as well as the interactive page.

## Update in 60 seconds

Edit [profile.config.json](profile.config.json) on main, change a value inside the quotes, regenerate locally, review and commit the intended files. Use only public text. All examples below illustrate format. They are not new biographical claims. Empty personal fields disappear. Copy LinkedIn text manually. No scraping or automatic synchronization.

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

The calendar shows GitHub’s rolling contribution window. Month labels keep at least 40 SVG units between their starting positions, including short partial months. January 1 does not reset a streak or the rolling totals. Older contributions can leave the window as it advances. Streaks count consecutive calendar days with contributions over the last 365 days through the latest GitHub day, including today. Current streak carries yesterday’s run through an unfinished day in India. The first contribution recorded for today extends it once. A completed day with zero contributions breaks the run at midnight IST. The next active day starts at one. No streak freezes apply. Active days count all nonzero days in that window. The pilot traces a decorative path across the calendar. Reduced motion disables the trail, blinking, glow changes and glitch. GitHub supports the banner as a collapsible menu. It does not run commands.

The workbench uses detected languages and graph dependencies alongside additional_stack. Logo paths come from [Simple Icons](https://github.com/simple-icons/simple-icons) under [CC0](https://github.com/simple-icons/simple-icons/blob/develop/LICENSE.md). NetworkX, PyG and PyVis use custom graph symbols. Logos belong to their respective owners.

The inline map animates automatically. GitHub does not pass cursor coordinates to embedded images. The earlier standalone game in docs is independent of the profile. In the README, tap the banner to reveal the terminal, then tap again to close. The scout shows a fixed hand in the README and changes only when a rebuilt README with a different hand is published. Only a winning pick reveals the introduction. The Shuffle link opens docs/intro.html, which picks a new hand on every visit. The terminal replays every 20 seconds.

The fixed artwork in scripts/lettering.json uses outlines for the motto in [Rubik Glitch](https://fonts.google.com/specimen/Rubik+Glitch), the banner alias in Chiller, and the personal signature in [Hugh is Life Personal Use by Billy Argel](https://www.1001fonts.com/hugh-is-life-personal-use-font.html). No font files are required at runtime.

The custom SVG panels embed a Latin subset of [Roboto](https://github.com/google/fonts/tree/main/ofl/roboto) with its [OFL license](scripts/Roboto-OFL.txt). Native Markdown and disclosure labels use GitHub’s system font.

## Automatic updates

At the hour and half hour, the image service reads the public contribution calendar and public repository metadata. It validates the calendar before replacing the last successful images. No GitHub credential is configured on the image service. Public requests only retrieve fixed SVGs. Check the X-Profile-Updated response header for freshness. A snapshot value indicates the bundled fallback.

The email icon opens Gmail with an editable draft. Visitors choose whether to send it. Update gmail_compose in scripts/build.py to change the message.

Follow the trace renders three public project titles and descriptions together. A public description of at least 48 characters takes priority, then a configured blurb, a shorter description or a project label. The entire image links to the repository list.

The timer runs at minutes 00 and 30. Total contributions comes from the same calendar as the heat map, including anonymized private contributions when sharing is enabled. Total commits counts commits authored by the profile owner over the past 365 days on default branches of accessible owned non-fork repositories. These totals measure different activity and can differ.

| Activity data | Refresh | Check the response header |
|---|---|---|
| Heat map and total contributions | Every half hour | X-Profile-Updated |
| Total commits, PRs, merged PRs and issues | Every half hour | X-Commits-Updated |
| Stars and languages | Daily at midnight in India | X-Stats-Updated |

The first successful refresh of each IST day fetches all private aggregates including commits. Later slots reuse one query for commits, PRs, merged PRs and issues. All four counts share X-Commits-Updated. Stars and languages retain the daily snapshot. The app uses a fresh read-only installation token for each query. A failed query preserves the last successful snapshot and retries on the next timer tick. Check both activity themes and compare timestamps after the next boundary. GitHub image caching can delay visible updates. Never publish credentials or private repository lists.

The Activity image ends with the statistics cards. Use the response headers above to check freshness. Stars and language shares use the same repository scope as commits. Language percentages reflect GitHub language bytes rounded to tenths, with small entries grouped as Other. PRs, merged PRs and issues are lifetime viewer totals accessible to the reader.

Workbench groups languages, platforms, development tools and security tools. Platforms and security entries are curated in the private renderer.

The service retains previous images if a source fails, public API limits are reached or the project set exceeds its safety bounds (20 eligible repositories or 30 listed). The read-only GitHub timer checks the results independently. GitHub may delay scheduled checks.

## New repositories

The local new_repo.py helper uses GitHub CLI as astifo. Run python scripts/new_repo.py preview to inspect pending repositories, or use apply to initialize them. The initial baseline records existing repository IDs in ignored local storage. Keep this file on the automation machine. The helper skips forks, mirrors, archived projects and templates. It preserves existing instructions and README text. Conflicts require review. It never executes project code or copies project data into this repository.
