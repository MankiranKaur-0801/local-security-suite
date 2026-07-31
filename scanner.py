import socket
import logging

TARGET_IP = "127.0.0.1"
PORTS_TO_SCAN = [21, 22, 80, 443, 8000]
LOG_FILE = "scan_results.txt"

# Set up logging to save to a file AND print to the terminal screen
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE, mode="a"), # "a" means append new data to the file
        logging.StreamHandler()                 # This keeps printing to your terminal screen
    ]
)

logging.info(f"[*] Scanning target: {TARGET_IP}")

for port in PORTS_TO_SCAN:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(2.0)
        result = s.connect_ex((TARGET_IP, port))
        
        if result == 0:
            logging.info(f"[+] Port {port} is OPEN")
            try:
                s.send(b"Hello\r\n")
                banner = s.recv(1024).decode().strip()
                if banner:
                    # Clean up multi-line banners for a neat text file layout
                    clean_banner = banner.replace('\n', ' | ').replace('\r', '')
                    logging.info(f"    --> Service Banner: {clean_banner}")
            except:
                logging.info("    --> Service Banner: No response data")
        else:
            logging.info(f"[-] Port {port} is CLOSED")
