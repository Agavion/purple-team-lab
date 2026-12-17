# Purple team lab

My learn-in-public notebook for becoming a purple teamer: equally dangerous on red and blue.
Every lab is one full loop on a single [MITRE ATT&CK](https://attack.mitre.org) technique:

1. **Attack**: run it in my home lab and record exactly what I did.
2. **Detect**: find the trace in the logs and write a rule that catches it.
3. **Harden**: apply the fix and prove the rerun fails or gets caught.

## How the progress board works

- Each lab lives in `labs/NNNN-short-name/README.md`. Start by copying `labs/_template/`.
- The fields at the top of that file (tactic, attacked, detected, stages, verify) are the only thing the board reads.
- On every push, the GitHub Action in `.github/workflows/progress.yml` runs `scripts/build_progress.py`,
  which rebuilds `docs/progress.json`. The site in `docs/` reads that file, so the board, track bars and lab cards update themselves.
- Profile links and stage targets live in `profile.json`.

The site is served from `docs/` with GitHub Pages.

## Follow along

I post every write-up on [Cyberr](https://cyberr.ai/u/alejandro), the cybersecurity professional network.
Join free with [my link](https://cyberr.ai/join/CYBERR-3323-D3DA). I'm a Cyberr ambassador, so I may earn a reward when you sign up through it.

Also on [LinkedIn](https://www.linkedin.com/in/alejandro-nunez-63391a217/).
