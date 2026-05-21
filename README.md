# OmniChange | Premium Real-Time Currency Converter

OmniChange is a responsive, highly-optimized, and premium Currency Converter web application built using **Python, Django, Vanilla JavaScript, HTML5, and CSS3**.

## ✨ Features

- **Real-Time Calculations:** Converts currencies dynamically as you type (with smart debounce to optimize network overhead).
- **Interactive Searchable Selectors:** Custom-built searchable dropdown menus to easily filter and select from over 160+ world currencies.
- **Glassmorphism Premium Design:** A state-of-the-art UI utilizing vivid neon gradients, dark background aesthetics, glass backdrop blurs, and interactive hover effects.
- **Dynamic Trend Charting:** Renders responsive and high-fidelity 7-day, 30-day, and 1-year rate performance charts utilizing **Chart.js**.
- **Popular Conversion Cards:** Side-grid that dynamically populates popular cross-rates based on your selected source currency.
- **Flag-CDN Integration:** Seamlessly loads high-quality national flag icons for all currencies.
- **Resilient Caching Engine:** Features a multi-tiered caching mechanism (memory + local file cache) to guarantee immediate response times and provide offline/error fallbacks when the live API is unreachable.

---

## 🛠️ Technology Stack

- **Backend:** Python 3.11, Django 5.2, Requests
- **Frontend:** Vanilla JS (ES6+), HTML5, CSS3 Custom Properties (Variables)
- **Visuals & Fonts:** Google Fonts (Plus Jakarta Sans), FontAwesome Icons, Chart.js

---

## 🚀 How to Run the Project

Follow these steps to launch the application locally:

### 1. Prerequisite Checks
Make sure you are in the project folder. If using a terminal, navigate to:
```bash
cd C:\Users\gtpav\.gemini\antigravity\scratch\currency_converter
```

### 2. Verify dependencies
Ensure `django` and `requests` are installed in your environment:
```bash
pip install django requests
```

### 3. Run the Development Server
Start the Django development server:
```bash
python manage.py runserver
```

### 4. Access the Application
Open your browser and navigate to:
**[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 📂 Project Architecture

```
currency_converter/
│
├── manage.py                     # Django CLI utility
├── db.sqlite3                    # Local SQLite Database
├── README.md                     # Project documentation
│
├── currency_project/             # Main project settings
│   ├── settings.py               # Application configurations
│   ├── urls.py                   # Main project URL routing
│   └── wsgi.py / asgi.py
│
└── converter/                    # Currency Converter App
    ├── urls.py                   # View mappings
    ├── views.py                  # API, conversion logic, and caching
    │
    ├── templates/
    │   └── converter/
    │       └── index.html        # Premium glassmorphism layout
    │
    └── static/
        └── converter/
            ├── css/
            │   └── style.css     # Clean CSS & animations
            └── js/
                └── main.js       # Live API requests & searchable select dropdowns
```
