# Trainer Notes — Session Planning and Delivery

This file contains trainer-level guidance for running the modules in this repository. Read this first before delivering any lab.

## General guidance
- Keep classes interactive: ask "why" frequently and ask learners to justify each step.
- Prioritize safety: never run untrusted binaries on your host. Use an isolated VM snapshot that can be reverted.
- Encourage students to document their steps — that is the main learning outcome.
- For remote sessions, allow breakout rooms for hands-on tasks and assign one helper per room (TAs if possible).

## Timing guideline (half-day workshop)
- Intro and objectives: 15 minutes
- Hands-on module #1: 45–60 minutes
- Short break: 10 minutes
- Hands-on module #2: 45–60 minutes
- Wrap-up & Q/A: 15 minutes

## Troubleshooting checklist
- If Wireshark cannot open PCAP: ensure file path permissions, correct file extension
- If Volatility errors on memory image: ensure correct profile and matching OS/kernel symbols
- If Splunk/Wazuh queries return no results: check index and time range
