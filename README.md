# 🧪 Swag Labs Automation Test Suite  
**Playwright + Python + Pytest + Allure**

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Automation-2EAD33?style=flat&logo=playwright&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Framework-0A9EDC?style=flat&logo=pytest&logoColor=white)
![Allure](https://img.shields.io/badge/Allure-Reporting-FF6A00?style=flat&logo=allure&logoColor=white)

---

This repository contains an end-to-end UI automation framework for **Swag Labs**, implemented using **Python**, **Playwright**, **Pytest**, and **Allure Reporting**.

The framework follows the **Page Object Model (POM)** design pattern and covers **three independent test scenarios**, which can be executed individually or together in a sequential manner.

---

## 🚀 Tech Stack

- **Language:** Python 3.9+
- **Automation Tool:** Playwright
- **Test Framework:** Pytest
- **Reporting:** Allure Report
- **Design Pattern:** Page Object Model (POM)

---

## 📁 Project Structure

```
project/
│
├── pages/                      # Page Object classes
│   ├── login_page.py
│   ├── home_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── confirmation_page.py
│
├── tests/                      # Test scenarios
│   ├── test_locked_out_user.py
│   ├── test_standard_user_purchase.py
│   └── test_performance_glitch_user_purchase.py
│
├── utils/
│   └── utils.py
│
├── conftest.py                 # Playwright & Pytest setup
├── requirements.txt
└── README.md
```

---

## 🧪 Test Scenarios Covered

### 1️⃣ Locked Out User Login Validation
- Verifies `locked_out_user` cannot log in
- Validates correct error message

### 2️⃣ Standard User Purchase Flow
- Login as `standard_user`
- Add products to cart
- Complete checkout
- Verify order confirmation
- Logout successfully

### 3️⃣ Performance Glitch User Purchase Flow
- Login as `performance_glitch_user`
- Sort products **Z → A**
- Add and remove products
- Complete checkout
- Verify order confirmation
- Logout successfully

✔ Each scenario:
- Can be executed **individually**
- Can be executed **sequentially together**

---

## ⚙️ Prerequisites

- Python 3.9 or later
- Git
- Internet connection (for Playwright browser installation)

---

## 🔧 Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone <your-github-repo-url>
cd <project-folder>
```

---

### 2️⃣ Create & Activate Virtual Environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

If `requirements.txt` is not present:
```bash
pip install pytest playwright allure-pytest
```

---

### 4️⃣ Install Playwright Browsers
```bash
playwright install
```

---

## ▶️ Test Execution

### ✅ Run All Tests Sequentially
```bash
pytest
```

---

### ▶️ Run Individual Test Scenarios

**Locked Out User Test**
```bash
pytest tests/test_locked_out_user.py
```

**Standard User Purchase Test**
```bash
pytest tests/test_standard_user_purchase.py
```

**Performance Glitch User Purchase Test**
```bash
pytest tests/test_performance_glitch_user_purchase.py
```

---

## 📊 Allure Report Generation

### 1️⃣ Run Tests with Allure Results
```bash
pytest --alluredir=allure-results
```

### 2️⃣ Generate & View Allure Report
```bash
allure serve allure-results
```

⚠️ The Allure report is generated after every execution using the above command.

---

## 🌐 Test Application

- **Application URL:** https://www.saucedemo.com/
- **Browser:** Chromium (default)
- **Execution Mode:** Headed  
  *(Can be changed to headless in `conftest.py`)*

---

## 👤 Author

**Ehsan Tanvir**  
Automation Test Engineer  
