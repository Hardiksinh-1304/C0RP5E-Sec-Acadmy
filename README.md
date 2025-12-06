# Cybersecurity Training Repository — Detailed Edition

This repository is a trainer-ready, fully-documented set of practical labs and teaching materials designed to be delivered as workshops or classroom sessions. 
Everything is written as if a human instructor prepared the module (practical tips, expected outputs, troubleshooting, and debrief notes).

Included modules (fully detailed):
- `labs/malware-analysis-lab/` — full static & dynamic analysis lab (safe simulated artifacts, IOCs, Volatility commands, CAPA/PEStudio guidance, YARA rule example)
- `labs/network-packet-analysis-lab/` — Wireshark-based PCAP lab with sample CSV summary, filters, packet walkthroughs and step-by-step tasks
- `labs/siem-investigation-lab/` — SIEM alert triage & response lab with realistic CSV logs, Splunk/Wazuh query examples, severity reasoning, remediation checklist

Other resources:
- `slides/` — slide outlines & speaker notes for each session
- `worksheets/` — student worksheets for each lab (forms to fill while working)
- `scripts/` — helper scripts (log parser, pcap-to-csv summary)
- `writeups/` — instructor writeups & debriefs (long-form explanations)
- `trainer-notes/` — session planning, timing, troubleshooting, answers rationale

**Important safety note:** This repository contains no real malware binaries. All malware behavior is simulated via controlled examples and dummy artifacts (CSV/JSON). Do NOT run untrusted binaries. If delivering a malware lab in a classroom, use isolated VMs and specialized sandboxing infrastructure (e.g., Cuckoo sandbox, unprivileged hosts with no network or with simulated internal network).

---
How to use this repo:
1. Pick a lab folder
2. Read the module `README.md` and `instructions.md` as the instructor
3. Provide learners with only the `exercise/` or `artifacts/` files required (no instructor-only answer keys during the session)
4. Run hands-on exercises and debrief using `answers.md` and `writeups/` materials
