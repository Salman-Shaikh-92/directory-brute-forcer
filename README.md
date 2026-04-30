# Directory Brute Force Tool 🚀

A lightweight Python script designed to find hidden directories on a target website by testing a list of common directory names.

## Features
* Fast directory discovery.
* Easy to customize wordlist.
* Real-time status reporting.

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/directory-brute-forcer.git](https://github.com/YOUR_USERNAME/directory-brute-forcer.git)
Navigate to the folder:

Bash
cd directory-brute-forcer
Install dependencies:

Bash
pip install -r requirements.txt
Usage
Simply run the script:

Bash
python main.py
Disclaimer
This tool is for educational purposes only. Do not use it on websites without permission.


---

### Step 3: Files Upload Karein
Agar aapko Git Commands nahi aati, to tension mat lo, aap direct browser se kar sakte ho:
1. Apne GitHub repo page pe **"uploading an existing file"** link pe click karein.
2. Apni teeno files (`main.py`, `requirements.txt`, `README.md`) ko drag and drop karein.
3. Bottom mein **"Commit changes"** button pe click kar dein.

---

### Ek Choti Si Tip (Code Update)
Aapki script mein ek choti si cheez improve kar sakte ho. `google.com` ki jagah user se input le lo taaki script flexible ban jaye:

```python
import requests

# User se target mangne ke liye
target = input("Enter target URL (e.g., https://example.com): ")
words = ["admin", "login", "api", "v1", "test"] # Apni list badi kar sakte ho

print(f"Scanning: {target}...\n")

for op in words:
    url = f"{target}/{op}"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"[+] Found: {url}")
    except:
        pass