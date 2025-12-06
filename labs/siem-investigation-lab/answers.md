# SIEM Lab — Detailed Answers & Rationale

## Observations
- User `alice` experienced 5 failed login attempts from `203.0.113.10` followed by a successful login. This indicates possible credential guessing or brute-force that may have succeeded.
- User `bob` shows a single failed and then successful attempt; this may be benign.

## Counts & timing
- Failed attempts before success for alice: 5
- Time between first failure and success: 38 seconds

## Severity Recommendation
- Suggested severity: **Medium to High**. Justification: Multiple failures in short window followed by success indicates potential compromise. Severity should be raised to High if alice has privileged access or if there are signs of post-login malicious activity.

## Immediate Recommended Actions
1. Isolate the host used by alice (if known). If not, force logout and reset credentials for alice.
2. Block source IP `203.0.113.10` at the firewall or add to temporary blocklist (subject to policy).
3. Check other logs (application, VPN, EDR) for lateral movement or data access.
4. Start full forensic capture if suspicious (memory + disk image) and preserve chain of custody.

## Example Splunk detection search (simple)
```
| inputcsv authentication_logs.csv 
| where username="alice" 
| stats count(eval(status=="FAILED")) as failed_count, min(timestamp) as first_time, max(timestamp) as last_time by source_ip 
| where failed_count >= 5 AND last_time - first_time < 60
```
(This is pseudocode; convert timestamps as needed)

## Example Wazuh rule idea (pseudo)
- Condition: more than N failed auth events for same username+IP within M minutes followed by success
- Trigger: Alert to SOC, prompt manual review
