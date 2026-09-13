# Pricevana — Intelligent Price Tracking & Buying Assistant

<p align="center">
  <strong>Track prices. Understand trends. Buy at the right time.</strong>
</p>

<p align="center">
  Pricevana is a full-stack shopping intelligence platform that combines price tracking,<br>
  historical analysis, lightweight machine learning, and savings discovery in one interface.
</p>

<p align="center">
  <a href="https://pricevana.vercel.app/">Live Demo</a> •
  <a href="https://github.com/Deepanshu779/Pricevana">Source Code</a> •
  <a href="https://github.com/Deepanshu779">Developer</a>
</p>

---

## Overview

Pricevana helps shoppers make more informed purchase decisions before buying a product online.

A user can submit a supported product URL and Pricevana processes available product and pricing signals to present a practical buying view, including current pricing, historical movement, a short-term machine-learning estimate, and potential savings opportunities.

The project was built as a practical demonstration of combining **web development, web scraping, data processing, REST APIs, and machine learning** into a single user-facing application.

### Supported marketplaces

- Amazon India
- Flipkart
- Myntra

---

## Why Pricevana?

Online shopping often answers **“What is the price?”** but not necessarily **“Is this a good time to buy?”**

Pricevana attempts to answer the second question by combining multiple signals rather than relying on the current listed price alone.

```text
Product URL
     ↓
Product & Price Signals
     ↓
Historical Trend Analysis
     ↓
Machine-Learning Forecast
     ↓
Buy-Timing Score
     ↓
Savings & Coupon Opportunities
     ↓
Purchase Decision
```

> **Note:** Price forecasts are estimates generated from available data and should not be considered guaranteed future prices.

---

## Key Features

| Feature | What it does |
| --- | --- |
| **Product URL Analysis** | Accepts supported marketplace product links and extracts relevant product information. |
| **Price History** | Presents historical pricing trends and helps identify previous low-price points. |
| **7-Day Price Forecast** | Uses lightweight linear regression to estimate near-term price movement. |
| **Buy-Timing Score** | Converts pricing signals into a simple decision-oriented indicator. |
| **Coupon Discovery** | Surfaces available promotional opportunities and potential savings. |
| **Savings Workspace** | Organizes deals, alerts, coupons, wallet information, and spending-related views. |
| **Product Metadata Extraction** | Uses product metadata such as OpenGraph/Twitter image information for previews. |
| **Responsive UI** | Provides a responsive shopping dashboard with light and dark themes. |
| **Local + Cloud Configuration** | Supports local Flask development as well as deployed API endpoints. |

---

## Screenshots

### Price Tracking

![Pricevana Price Tracker](./frontend/static/images/hero-price-tracker.webp)

### Smart Savings

![Pricevana Smart Savings](./frontend/static/images/smart-savings.webp)

### Browser Assistant

![Pricevana Browser Assistant](./frontend/static/images/browser-assistant.webp)

---

## Architecture

Pricevana follows a modular frontend/backend architecture.

```text
┌──────────────────────────────┐
│        Frontend UI           │
│ HTML • CSS • JavaScript      │
│ Theme • Charts • Dashboard   │
└──────────────┬───────────────┘
               │ REST API
               ▼
┌──────────────────────────────┐
│       Flask Backend          │
│ Application Factory          │
│ Modular Blueprints           │
└──────────────┬───────────────┘
               │
       ┌───────┼────────┐
       ▼       ▼        ▼
   Validator  Scraper  ML Engine
       │       │        │
       └───────┼────────┘
               ▼
        Product / Deal Data
```

### Backend modules

The backend is organized around separate responsibilities:

- **Predictor API** — price prediction, comparison, AI advice, and similar-product endpoints.
- **Deals API** — deals and product search functionality.
- **Workspace API** — wallet, inbox, alerts, coupons, gift cards, spending analysis, and basket comparison.
- **Validator service** — URL validation and SSRF-related protection.
- **Scraper service** — marketplace scraping with a fallback path for development/demo scenarios.
- **ML engine** — scikit-learn based regression forecasting.

---

## Tech Stack

### Frontend

- HTML5
- CSS3
- JavaScript
- Chart.js
- Responsive dashboard UI
- Light / dark theme system

### Backend

- Python
- Flask
- Flask-CORS
- REST APIs
- Gunicorn

### Data, Scraping & Machine Learning

- Selenium
- WebDriver Manager
- BeautifulSoup4
- Requests
- NumPy
- Pandas
- Scikit-learn

### Tooling & Deployment

- Git & GitHub
- Vercel
- Render
- Python dotenv
- Automated tests with pytest

The backend dependencies are defined in `backend/requirements.txt`. fileciteturn5file0

---

## Project Structure

```text
Pricevana/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── predictor.py      # Prediction & comparison endpoints
│   │   │   ├── deals.py          # Deals & search endpoints
│   │   │   └── workspace.py      # Savings and workspace endpoints
│   │   ├── services/
│   │   │   ├── ml_engine.py      # Price forecasting
│   │   │   ├── scraper.py        # Marketplace scraping
│   │   │   └── validator.py      # URL validation / SSRF checks
│   │   ├── data/
│   │   │   └── mock_db.py        # Product and marketplace data
│   │   ├── __init__.py            # Flask application factory
│   │   └── config.py              # Application configuration
│   ├── app.py                     # Backend entry point
│   └── requirements.txt           # Python dependencies
│
├── frontend/
│   ├── index.html                 # Main application interface
│   └── static/
│       ├── css/                   # Theme and layout styles
│       ├── js/                    # Frontend configuration and theme logic
│       ├── images/                # Project and marketplace assets
│       ├── style.css
│       └── script.js
│
├── tests/
│   ├── __init__.py
│   └── test_app.py                # API tests
│
├── .env.example
├── .gitignore
├── Procfile
├── vercel.json
└── README.md
```

---

## Getting Started

### Prerequisites

Make sure the following are installed:

- Python 3.x
- pip
- Git
- A modern web browser

### 1. Clone the repository

```bash
git clone https://github.com/Deepanshu779/Pricevana.git
cd Pricevana
```

### 2. Install backend dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Start the Flask backend

```bash
python app.py
```

The API is available locally at:

```text
http://127.0.0.1:5000
```

### 4. Start the frontend

Open a second terminal from the project root and run:

```bash
cd frontend
python -m http.server 8000
```

Then open:

```text
http://localhost:8000
```

### 5. Run tests

From the project root:

```bash
python -m unittest tests/test_app.py -v
```

---

## Deployment

The project is structured for separate frontend and backend deployment.

| Component | Platform | Deployment URL |
| --- | --- | --- |
| Frontend | Vercel | https://pricevana.vercel.app/ |
| Backend | Render | https://pricevana.onrender.com |

---

## Design Principles

Pricevana is designed around a few practical product principles:

- **Decision-focused:** surface useful purchase signals instead of raw data alone.
- **Modular:** keep scraping, validation, APIs, and ML logic separated for easier maintenance.
- **Responsive:** provide a usable experience across screen sizes.
- **Transparent:** clearly present forecasts as estimates rather than guaranteed outcomes.
- **Extensible:** keep the architecture open for additional retailers, forecasting methods, and user features.

---

## Current Limitations

Pricevana is a portfolio/project implementation, so some marketplace behavior depends on external websites and available data.

Current limitations include:

- Marketplace page structures can change and affect scraping reliability.
- Forecast quality depends on the amount and quality of available price data.
- Some development/demo paths use fallback or in-memory data rather than a persistent production database.
- The current forecasting approach is intentionally lightweight and can be improved with richer time-series models.

---

## Roadmap

Planned improvements include:

- Persistent historical price storage
- More advanced time-series forecasting
- Broader marketplace support
- User accounts and persistent watchlists
- Scheduled price monitoring
- Price-drop notifications
- Browser extension support
- More resilient marketplace integrations
- Expanded automated testing and CI/CD

---

## Author

**Deepanshu Kumar Pandit**

B.Tech CSE (AI) student and developer interested in **AI/ML, Generative AI, and full-stack application development**.

- GitHub: [@Deepanshu779](https://github.com/Deepanshu779)
- LinkedIn: [Deepanshu Kumar Pandit](https://www.linkedin.com/in/deepanshu-kumar-pandit/)

---

## Live Project

**Pricevana:** https://pricevana.vercel.app/

If you find the project useful or interesting, consider giving the repository a ⭐.

---

<p align="center">
  Built with Python, Flask, JavaScript, Selenium, Scikit-learn and modern web technologies.
</p>
