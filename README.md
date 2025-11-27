# 🚀 Selenium Data Parser

A powerful and flexible **web-scraping & data-parsing tool** built with **Python + Selenium**.
This project automates browser interactions, extracts structured data (tables, listings, prices, etc.), and saves it in a clean, reusable format such as **CSV / JSON / Database**.

---

## 📌 Features

* 🔎 **Automated browsing with Selenium WebDriver**
* 📄 **Dynamic content parsing (JS-rendered pages)**
* 🧠 **Configurable XPaths / CSS selectors**
* ⏳ **Auto-wait system (WebDriverWait)**
* 💾 **Data export:** CSV, JSON, Excel or SQLite
* 🛠️ **Error handling & retry mechanism**
* 🧪 **Modular structure for easy extension**

---

## 🧰 Technologies Used

| Component                   | Description               |
| --------------------------- | ------------------------- |
| **Python 3.x**              | Main programming language |
| **Selenium WebDriver**      | Browser automation        |
| **Chrome / Firefox driver** | Real browser execution    |
| **Pandas**                  | Data processing           |
| **Logging**                 | Structured logs           |

---

## 📦 Installation

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/selenium-data-parser.git
cd selenium-data-parser
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate     # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download a WebDriver

Example for ChromeDriver:

[https://googlechromelabs.github.io/chrome-for-testing/](https://googlechromelabs.github.io/chrome-for-testing/)

Place driver into:

```
/drivers/chromedriver
```

---

## ▶️ Usage

### Run the parser

```bash
python main.py
```

### Example code structure

```
├── main.py
├── config/
│   ├── settings.py
│   └── selectors.json
├── parsers/
│   └── product_parser.py
├── utils/
│   ├── driver_setup.py
│   ├── export.py
│   └── logger.py
└── output/
    ├── results.csv
    └── logs.log
```

### Example output

```csv
title,price,rating,url
"iPhone 15",1200,4.8,"example.com/item1"
"Samsung S24",1100,4.7,"example.com/item2"
```

---

## ⚙️ Configuration

All selectors can be stored in **selectors.json**:

```json
{
  "product_title": "//h1[@class='title']",
  "product_price": "//span[@class='price']",
  "next_page": "//a[@rel='next']"
}
```

---

## 🐞 Logging

Logs are saved to `output/logs.log`:

```
[INFO] Starting driver...
[INFO] Parsing page 1
[WARNING] Element not found: rating
```

---

## 🧪 Running Tests

```bash
pytest tests/
```

---

## 📈 Future Improvements

* Add Docker support
* Add async scraping mode
* Integrate an API backend
* Add proxy rotation and anti-ban features

---

## 🤝 Contributing

Pull requests are welcome!
Before submitting, please run:

```bash
black .
flake8 .
pytest
```
