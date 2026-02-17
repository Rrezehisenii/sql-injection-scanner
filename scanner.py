import argparse
import requests
import time
from concurrent.futures import ThreadPoolExecutor

ERROR_KEYWORDS = [
    "sql syntax",
    "mysql",
    "sqlite",
    "syntax error",
    "database error"
]

def check_sql_injection(url):
    try:
        # baseline request
        r1 = requests.get(url, timeout=5)

        # mutated request
        mutated_url = url + "'"
        r2 = requests.get(mutated_url, timeout=5)

        for keyword in ERROR_KEYWORDS:
            if keyword in r2.text.lower():
                print(f"[SUSPICIOUS] SQL error detected at: {mutated_url}")
                return
        
        print(f"[OK] No obvious SQL error at: {url}")

    except Exception as e:
        print(f"[ERROR] {e}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--rate", type=float, default=0.5)
    parser.add_argument("--i-understand", action="store_true")
    args = parser.parse_args()

    if not args.i_understand:
        print("Use --i-understand flag to run this tool (educational use only).")
        return

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        executor.submit(check_sql_injection, args.url)
        time.sleep(args.rate)

if __name__ == "__main__":
    main()

