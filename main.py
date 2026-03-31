import argparse
from colorama import init
from modules.sqli_scanner import detect_sqli
from modules.header_analyzer import analyze_headers

init()

def banner():
    print("""
========================================
   VULN SCANNER - Python Security Tool
   Author: Raj Kiran
========================================
""")

def main():
    banner()

    parser = argparse.ArgumentParser(description="Python Vulnerability Scanner")

    parser.add_argument("--url", required=True, help="Target URL")
    parser.add_argument("--scan", required=True, choices=["sqli", "headers"], help="Scan type")
    parser.add_argument("--param", help="Parameter for SQLi (e.g., id)")

    args = parser.parse_args()

    if args.scan == "sqli":
        if not args.param:
            print("[-] Please provide --param for SQLi scan")
        else:
            detect_sqli(args.url, args.param)

    elif args.scan == "headers":
        analyze_headers(args.url)


if __name__ == "__main__":
    main()