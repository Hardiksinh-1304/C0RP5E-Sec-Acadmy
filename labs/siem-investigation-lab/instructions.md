# SIEM Lab — Trainer & Student Instructions (Detailed)

## Prep
- Provide `exercise/authentication_logs.csv` to learners (or project it).
- If using Splunk: create a small index with the CSV imported or use `| inputcsv authentication_logs.csv` in a search.
- If using Wazuh/ELK: explain how to ingest CSV or simulate events for the lab.

## Flow & Tasks
1. Scenario: You are a junior SOC analyst reviewing an alert about multiple failed login attempts on user `alice` followed by a success.
2. Task 1: Load the CSV and filter by username `alice`. Count failed attempts within a 5-minute window.
3. Task 2: Identify source IP(s) and check if they are internal/known external addresses.
4. Task 3: Decide severity (Low/Medium/High) and justify the choice. Consider impact (privileged user?) and context.
5. Task 4: Propose immediate containment steps and follow-up investigation tasks.
6. Task 5 (optional): Show how to build a Splunk or Wazuh rule to detect similar patterns.

## Teaching tips
- Encourage numeric reasoning: count and time windows.
- Discuss business context — for some organizations, any brute-force should be High.
- Show enrichment steps: DNS/WHOIS lookup, geolocation, and threat intel checks.
