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
    git clone [https://github.com/Salman-Shaikh-92/directory-brute-forcer.git](https://github.com/Salman-Shaikh-92/directory-brute-forcer.git)
    cd directory-brute-forcer
    ```

2.  **Set Up Environment** (Optional but Recommended)
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install requests
    ```

---

## 🛠 Usage

To start scanning, simply execute the script:

```bash
python main.py
