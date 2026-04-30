---

## 🛡️ Disclaimer

**For Educational Purposes Only.**
The use of this tool for attacking targets without prior mutual consent is illegal. It is the end user's responsibility to obey all applicable local, state, and federal laws. Developers assume no liability and are not responsible for any misuse or damage caused by this program.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/YOUR_USERNAME/directory-brute-forcer/issues).

---

### ⭐ Show your support
If you find this project useful, give it a **Star** on GitHub!

---

### Tips for GitHub:
1. **Badges:** Maine upar badges (Python version, License) add kiye hain, ye GitHub pe bahut professional lagte hain.
2. **License:** GitHub pe repository banate waqt **MIT License** select kar lena, wo standard hoti hai.
3. **Screenshots:** Agar ho sake to terminal ka ek screenshot leProfessional standard ki README wahi hoti hai jo dekhne mein clean ho aur jisme saari information clear di gayi ho. Aapke script ke liye maine niche ek ekdam mast version taiyar kiya hai, isko copy-paste karlo:

---

# 🕵️‍♂️ Directory Buster: Simple Brute-Forcer

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Type](https://img.shields.io/badge/cybersecurity-tool-red)

A lightweight, efficient Python-based tool designed for security researchers and developers to discover hidden directories and paths on web servers. This script automates the process of URL fuzzing using a predefined wordlist.

---

## ✨ Features

*   **Fast Scanning:** Lightweight implementation using the `requests` library.
*   **Customizable Wordlist:** Easily add or remove directories to suit your target.
*   **Status Code Filtering:** Specifically identifies successful (200 OK) hits.
*   **Minimalist Design:** No complex configurations required—plug and play.

---

## 🚀 Installation

Follow these steps to get the tool running on your local machine:

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/directory-brute-forcer.git](https://github.com/YOUR_USERNAME/directory-brute-forcer.git)
    cd directory-brute-forcer
    ```

2.  **Set Up Environment** (Optional but Recommended)
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

---

## 🛠 Usage

To start scanning, simply execute the script:
```bash
python main.py
