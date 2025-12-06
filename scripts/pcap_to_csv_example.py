# This is a helper script outline to convert a pcap to a CSV summary using pyshark.
# It is provided as an example. Install pyshark: pip install pyshark
# Note: This script requires tshark installed on the system.

import pyshark
import csv
import sys

def pcap_to_csv(pcap_file, csv_out):
    cap = pyshark.FileCapture(pcap_file)
    with open(csv_out, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['timestamp','src_ip','dst_ip','protocol','info'])
        for pkt in cap:
            try:
                proto = pkt.highest_layer
                src = getattr(pkt, pkt.transport_layer.lower()).src if hasattr(pkt, 'transport_layer') else pkt.ip.src if 'IP' in pkt else ''
            except Exception:
                proto = pkt.highest_layer
                src = ''
            info = pkt.summary_line if hasattr(pkt, 'summary_line') else str(pkt)
            writer.writerow([pkt.sniff_time, getattr(pkt, 'ip.src', ''), getattr(pkt, 'ip.dst', ''), proto, info])

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Usage: python pcap_to_csv_example.py sample.pcap output.csv')
    else:
        pcap_to_csv(sys.argv[1], sys.argv[2])
