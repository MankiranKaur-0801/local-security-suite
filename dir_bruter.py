import requests
import sys
import logging

TARGET_URL = "http://127.0.0.1:8000"
WORDLIST_FILE = "wordlist.txt"
LOG_FILE = "scan_results.txt"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE, mode="a"),
        logging.StreamHandler()
    ]
)

try:
    with open(WORDLIST_FILE, "r") as file:
        words = file.read().splitlines()
except FileNotFoundError:
    logging.error(f"[-] Error: Could not find wordlist file: {WORDLIST_FILE}")
    sys.exit()

logging.info(f"[*] Starting directory discovery on: {TARGET_URL}")

for word in words:
    full_url = f"{TARGET_URL}/{word}"
    try:
        response = requests.get(full_url, timeout=3.0, allow_redirects=False)
        
        if response.status_code == 200:
            logging.info(f"[+] Found (Status 200 OK): {full_url}")
        elif response.status_code == 301 or response.status_code == 302:
            logging.info(f"[!] Redirect (Status {response.status_code}): {full_url}")
        elif response.status_code == 403:
            logging.info(f"[*] Restricted (Status 403 Forbidden): {full_url}")
            
    except requests.exceptions.RequestException:
        logging.info(f"[-] Connection failed to: {full_url}")
