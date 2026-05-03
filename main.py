import requests

# Target change karo apne hisaab se
target = "http://testphp.vulnweb.com"  

# Common directories jo vulnerable sites mein milte hain
wordlist = [
    "admin", "login", "backup", "config", "wp-admin",
    "images", "css", "js", "uploads", "api",
    "robots.txt", ".git/config", ".env", "phpinfo.php"
]

print(f"[*] Scanning {target}...\n")

for word in wordlist:
    url = f"{target}/{word}"
    
    try:
        response = requests.get(url, timeout=5)
        
        # Multiple success indicators
        if response.status_code in [200, 301, 302, 403]:
            print(f"[+] Found: {url} (Status: {response.status_code})")
        elif response.status_code == 404:
            pass  # Not found — kuch mat karo
        else:
            print(f"[?] {url} returned: {response.status_code}")
            
    except requests.ConnectionError:
        print(f"[-] Connection error: {url}")

print("\n[*] Scan complete!")
