# Network Lab — Detailed Answers & Explanations

> NOTE: Values below use the CSV example in `exercise/sample_network_traffic.csv`

1. DNS domain observed: example.com
2. HTTP Host: www.example.com, URI: /index.html
3. ICMP ping observed: 192.168.1.10 -> 8.8.8.8 (Echo request), 8.8.8.8 -> 192.168.1.10 (Echo reply)
4. Suspicious item: POST to api.example.net from internal host might warrant review (what is uploading?)
5. Investigate further: check host logs, web server logs, EDR process list (to see what created POST), and check if that IP maps to known C2 infra.
