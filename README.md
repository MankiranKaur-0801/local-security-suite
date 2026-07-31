# Local Security Testing Suite (Python)

A modular security tool suite written in Python, designed for local infrastructure enumeration and web application path mapping. This project demonstrates foundational knowledge in network programming and automation.

## Features
- **TCP Port Scanner**: Written in Python using the `socket` library. Utilizes context managers to manage connections cleanly and features raw banner-grabbing to identify running services.
- **Directory Brute-Forcer**: Built using the Python `requests` library to discover hidden paths via custom wordlists. Tracks explicit HTTP status codes (`200`, `301/302`, `403`) while disabling automatic redirects.
- **Automated Logging**: Implements dual-stream logging (printing live to the terminal console and writing to a `scan_results.txt` file simultaneously) via Python's built-in `logging` engine.

## Skills Demonstrated
- Network Socket Programming (`socket`)
- HTTP Protocol Interaction (`requests`)
- Automation & File I/O (Logging & Data Management)
- Error and Exception Handling in Python

## Setup and Installation
1. Clone or download these repository files into a folder.
2. Install the required Python web library:
   ```bash
   pip install requests
   ```

## How to Test Locally
1. Start a simulated local target server using Python's built-in hosting module:
   ```bash
   python -m http.server 8000
   ```
2. Open a separate terminal tab and execute the tools:
   ```bash
   python scanner.py
   python dir_bruter.py
   ```
3. Check the automatically generated `scan_results.txt` file in your directory to review the saved logs.
