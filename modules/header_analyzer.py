from utils.request_handler import send_request
from colorama import Fore

def analyze_headers(url):
    print(Fore.CYAN + "\n[+] Analyzing Security Headers...\n")

    response = send_request(url)

    if not response:
        return

    headers = response.headers

    security_headers = [
        "Content-Security-Policy",
        "Strict-Transport-Security",
        "X-Frame-Options",
        "X-Content-Type-Options"
    ]

    for header in security_headers:
        if header in headers:
            print(Fore.GREEN + f"[OK] {header}: {headers[header]}")
        else:
            print(Fore.RED + f"[MISSING] {header}")