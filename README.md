# 🔐 Python Vulnerability Scanner

A modular Python-based vulnerability scanner designed to detect **SQL Injection vulnerabilities** and **HTTP security misconfigurations**.

---

## 🚀 Features

- 🔍 SQL Injection Detection (Payload-based testing)
- 🛡️ Security Header Analysis (CSP, HSTS, X-Frame-Options, etc.)
- ⚡ Multi-threaded scanning for faster performance
- 🎨 Colored CLI output for better readability
- 📊 JSON Report Generation
- 🧩 Modular architecture (easy to extend)

---

## 🛠️ Tech Stack

- Python 3
- requests
- colorama
- concurrent.futures

---

## 📂 Project Structure
vuln-scanner/
│
├── main.py
├── requirements.txt
├── README.md
│
├── modules/
│ ├── sqli_scanner.py
│ └── header_analyzer.py
│
├── utils/
│ └── request_handler.py
│
├── payloads/
│ └── sqli_payloads.txt
│
├── reports/
│ └── report_generator.py


---

## ⚙️ Installation

```bash
git clone https://github.com/YOUR_USERNAME/vuln-scanner.git
cd vuln-scanner
pip install -r requirements.txt
▶️ Usage
🔹 SQL Injection Scan
python main.py --url "http://testphp.vulnweb.com/listproducts.php" --scan sqli --param cat
🔹 Header Analysis
python main.py --url "http://example.com" --scan headers
📊 Sample Output
[+] Running SQL Injection scan...

[VULNERABLE] Payload: ' OR '1'='1
[SAFE] Payload: admin' --
📈 Future Enhancements
HTML Report Generation
Directory Bruteforce Scanner
Subdomain Enumeration
Authentication Testing Module
⚠️ Disclaimer

This tool is developed for educational purposes only.
Do not use it on systems without proper authorization.

👨‍💻 Author

Raj Kiran

Aspiring Cybersecurity Analyst
Focus: VAPT | SOC | GRC

---

# 🌟 2. Add `.gitignore` (Important)

Create file: `.gitignore`

```bash
__pycache__/
*.pyc
*.log
reports/*.json
.env