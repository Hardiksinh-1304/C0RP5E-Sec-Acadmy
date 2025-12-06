# Network Packet Lab — Trainer & Student Instructions (Detailed)

## Instructor prep
- Provide learners with Wireshark installed (latest stable). If learners cannot run Wireshark, provide `exercise/sample_network_traffic.csv` for offline analysis.
- The PCAP included here is represented via CSV summaries (safe). If you prefer to use a real PCAP, generate a small one by running `tcpdump -w sample.pcap` while performing simple browsing/pings in an isolated network.

## Learning objectives recap
- Identify DNS lookups and responses, extract queried domains
- Identify HTTP GET requests and extract host & URI
- Identify ICMP echo requests/replies and infer ping behavior
- Use display filters: `dns`, `http`, `icmp`, `tcp`

## Student step-by-step
1. Open Wireshark and load `sample_network_traffic.pcap` (or open the CSV in Excel).
2. Identify and note UI panes: packet list, details, bytes.
3. Apply filter `dns`. Note at least one queried domain — write it in `worksheet.md`.
4. Apply filter `http`. Find one HTTP GET request and record Host and URI.
5. Apply filter `icmp`. Note any echo request/reply pairs and record source/destination IPs.
6. Optional: Right-click an HTTP packet -> Follow -> TCP Stream. Summarize the conversation.

## Teaching tips
- Demonstrate filters live; show how `dns` returns fewer packets and how to combine filters (`http && ip.src==192.168.1.10`).
- If students are confused about fields, show how to expand sections and read human-friendly names.
- Emphasize that PCAPs are essentially raw conversations; build a mental story of "who talked to whom" and "what was said".
