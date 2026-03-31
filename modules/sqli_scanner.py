from utils.request_handler import send_request
from concurrent.futures import ThreadPoolExecutor
from colorama import Fore
from reports.report_generator import save_report


def load_payloads(file_path):
    with open(file_path, "r") as f:
        return [line.strip() for line in f.readlines()]


def is_vulnerable(response_text):
    errors = [
        "you have an error in your sql syntax",
        "warning: mysql",
        "unclosed quotation mark",
        "quoted string not properly terminated",
        "sql syntax error"
    ]

    for error in errors:
        if error.lower() in response_text.lower():
            return True

    return False


def test_payload(url, param, payload):
    params = {param: payload}
    response = send_request(url, params=params)

    if response and is_vulnerable(response.text):
        return Fore.RED + f"[VULNERABLE] Payload: {payload}"
    return Fore.GREEN + f"[SAFE] Payload: {payload}"


def detect_sqli(url, param):
    payloads = load_payloads("payloads/sqli_payloads.txt")

    print(Fore.CYAN + "\n[+] Running SQL Injection scan...\n")

    results_list = []

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = executor.map(lambda p: test_payload(url, param, p), payloads)

    for result in results:
        print(result)
        results_list.append(result)

    save_report(results_list)