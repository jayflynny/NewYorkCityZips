#!/usr/bin/env python3
# borough_complaints.py
#
# Usage:
#   python borough_complaints.py -i INPUT.csv -s 2024-01-01 -e 2024-12-31 [-o OUTPUT.csv]

import argparse, csv, sys
from collections import defaultdict
from datetime import datetime

def main():
    parser = argparse.ArgumentParser() # Setting the arguements
    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-s", "--start", required=True)  # YYYY-MM-DD
    parser.add_argument("-e", "--end", required=True)    # YYYY-MM-DD
    parser.add_argument("-o", "--output")
    args = parser.parse_args()

    start = datetime.strptime(args.start, "%Y-%m-%d").date()
    end   = datetime.strptime(args.end, "%Y-%m-%d").date()

    counts = defaultdict(int) # Dictionary to count the complaints

    with open(args.input, newline="", encoding="utf-8") as f:
        rdr = csv.DictReader(f)
        for row in rdr:
            d = datetime.strptime(row["Created Date"], "%m/%d/%Y %I:%M:%S %p").date()
            if start <= d <= end:
                key = (row["Complaint Type"], row["Borough"])
                counts[key] += 1

    out = sys.stdout if not args.output else open(args.output, "w", newline="", encoding="utf-8")
    w = csv.writer(out)
    w.writerow(["complaint type", "borough", "count"])
    for (ctype, borough), c in sorted(counts.items()):
        w.writerow([ctype, borough, c])
    if out is not sys.stdout:
        out.close()

if __name__ == "__main__":
    main()
