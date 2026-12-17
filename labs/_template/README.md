---
title: Short name of the lab
date: 2026-12-17
technique: T0000.000
tactic: credential-access
attacked: no
detected: no
hardened: no
stages: fundamentals
verify: https://link-anyone-can-open-to-check-this
---

# Short name of the lab

Copy this folder to `labs/NNNN-short-name/`, fill in the fields above, and push.
The progress board on the site updates itself from these fields.

Fields:
- `technique`: the MITRE ATT&CK ID, from https://attack.mitre.org
- `tactic`: one of reconnaissance, initial-access, execution, persistence,
  privilege-escalation, defense-evasion, credential-access, discovery,
  lateral-movement, collection, command-and-control, exfiltration
- `attacked` / `detected` / `hardened`: yes once you've done that part and written it up below
- `stages`: which stages this lab counts toward, comma separated
  (fundamentals, recon-web, exploit-privesc, ad-attacks, logs-siem, detection-eng, incident-response)
- `verify`: a public link that proves it (room, badge, certificate, or this folder)

## Goal
What you set out to do, and why it matters to a real company.

## Lab setup
Machines, OS versions, network. A diagram or screenshot helps.

## Attack (red)
Exact commands and tools, with screenshots. What worked, what didn't.

## Detect (blue)
Where the attack showed up (log source, event IDs) and the rule that catches it.
Put the rule itself in this folder as `detection.yml` (Sigma format) or `wazuh.xml`.

## Harden
The fix you applied, and proof that rerunning the attack now fails or gets caught.

## What I learned
Two or three sentences. What you'd do differently next time.
