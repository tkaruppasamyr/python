import re
import argparse
import logging
from collections import Counter
from typing import List

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def extract_ips(filename: str, pattern: str = r'Failed password|Invalid user|authentication failure') -> List[str]:
    ips = []
    ip_pattern = re.compile(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b')
    try:
        with open(filename, 'r') as f:
            for line in f:
                if re.search(pattern, line, re.IGNORECASE):
                    matches = ip_pattern.findall(line)
                    for ip in matches:
                        if is_valid_ip(ip):
                            ips.append(ip)
    except FileNotFoundError:
        logging.error(f"File not found: {filename}")
        raise
    return ips
def is_valid_ip(ip: str) -> bool:
    """Check if an IP address is valid (0-255 for each octet)."""
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        if not 0 <= int(part) <= 255:
            return False
    return True

def count_ips(ips: List[str], top_n: int, threshold: int) -> None:
    """Count IP occurrences and print those above threshold."""
    counter = Counter(ips)
    logging.info(f"Total unique IPs found: {len(counter)}")
    for ip, count in counter.most_common(top_n):
        if count >= threshold:
            print(f"{ip} {count}")

def main():
    # Argument parsing
    parser = argparse.ArgumentParser(description="Count IP occurrences in a log file.")
    parser.add_argument("logfile", help="Path to the log file")
    parser.add_argument("--threshold", type=int, help="Minimum count to display")
    parser.add_argument("--top", type=int, default=10, help="Number of top IPs to show")
    args = parser.parse_args()

    logging.info(f"Processing file: {args.logfile}")
    ips = extract_ips(args.logfile)
    count_ips(ips, top_n=args.top, threshold=args.threshold)

if __name__ == "__main__":
    main()
