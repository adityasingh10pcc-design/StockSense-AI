# 📈 StockSense AI – Indian Stock Market Analysis & Prediction

An AI-powered stock market analysis platform built using Python and Flask to analyze historical stock data, evaluate machine learning models, and visualize market trends for Indian stocks listed on NSE and BSE.

## 🚀 Project Overview

StockSense AI combines machine learning, historical market data, and an interactive dashboard to explore stock market trends.

The platform uses historical stock prices to generate technical indicators and evaluate models for price estimation and market direction classification.

## ✨ Features

- Interactive stock market dashboard.
- Historical stock price visualization.
- Support for 8 Indian stocks.
- Historical market data using Yahoo Finance.
- Technical indicators and feature engineering.
- Machine learning models for price estimation.
- Market direction classification (UP/DOWN).
- Model evaluation using accuracy, MAE and RMSE.
- Responsive dark-themed user interface.

## 📊 Supported Stocks

| Company | Symbol |
|---|---|
| Reliance Industries | RELIANCE |
| Tata Consultancy Services | TCS |
| Infosys | INFY |
| HDFC Bank | HDFCBANK |
| ICICI Bank | ICICIBANK |
| Tata Motors | TATAMOTORS |
| State Bank of India | SBIN |
| ITC Limited | ITC |

## 🛠️ Tech Stack

**Backend**
- Python
- Flask
- SQLAlchemy
- Flask-Migrate

**Machine Learning**
- Pandas
- NumPy
- Scikit-learn
- Random Forest
- Logistic Regression

**Frontend**
- HTML
- CSS
- JavaScript
- Chart.js

**Data Source**
- Yahoo Finance (`yfinance`)

## 🧠 Machine Learning Approach

The project uses historical stock market data to create features such as:

- Moving Averages (MA5, MA10, MA20)
- Exponential Moving Averages (EMA20, EMA50)
- Relative Strength Index (RSI)
- MACD
- Bollinger Bands
- Daily Returns
- Volume Indicators
- Momentum Indicators

### Models

1. Random Forest Regressor – estimates stock prices.
2. Random Forest Classifier – classifies market direction.
3. Logistic Regression – classifies market direction.

### Model Evaluation

Models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

Model performance is evaluated on historical test data. Results may vary across stocks and time periods.

## 📁 Project Structure

```text
StockSense-AI/
│
├── controllers/
├── migrations/
├── ml/
│   ├── evaluation/
│   ├── features/
│   └── models/
│
├── models/
├── repositories/
├── services/
├── static/
│   ├── css/
│   └── js/
│
├── templates/
├── app.py
├── config.py
├── database.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/adityasingh10pcc-design/StockSense-AI.git
```

### 2. Open the project folder

```bash
cd StockSense-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000
```

## 🔮 Future Improvements

- Real-time market data integration.
- Improved prediction models.
- Interactive portfolio tracking.
- Watchlist functionality.
- Additional technical indicators.
- Improved model validation and backtesting.

## ⚠️ Disclaimer

StockSense AI is an educational and experimental machine learning project. Its model outputs are not guaranteed to be accurate and must not be treated as financial or investment advice.

## 👨‍💻 Author

**Aditya Singh**

Computer Engineering Student

GitHub: https://github.com/adityasingh10pcc-design

---

⭐ If you find this project interesting, consider giving it a star!