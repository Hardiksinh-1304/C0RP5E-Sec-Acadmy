#!/usr/bin/env python3
# Simple CSV log analyzer to count failed logins per username and source IP
import csv, sys, collections
def analyze(csvfile):
    counts = collections.defaultdict(int)
    rows = []
    with open(csvfile) as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(r)
            if r['status']=='FAILED':
                key=(r['username'], r['source_ip'])
                counts[key]+=1
    print('Failed attempts count per (username, source_ip):')
    for k,v in counts.items():
        print(f'{k}: {v}')
if __name__=='__main__':
    if len(sys.argv)<2:
        print('Usage: python log_analyzer.py authentication_logs.csv')
    else:
        analyze(sys.argv[1])
