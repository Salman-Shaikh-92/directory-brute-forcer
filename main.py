import requests

words = ["home","devices","admin","store","work","applications","softwears","api","games","test","admin","images","videos","documents","channels","ebooks","pdf","shopping","jobs","gmail","drive","app","site","hacker","check","fake"]
target="https://google.com"
for op in words:
    url = f"{target}/{op}"
    response = requests.get(url)
    if response.status_code == 200:
        print(f"[+] Found: {url}")
