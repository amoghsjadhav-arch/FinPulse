# 📈 FinPulse

FinPulse is a real-time stock market dashboard built using **FastAPI**, **Streamlit**, **Supabase**, and **Yahoo Finance**. It enables users to explore company fundamentals, compare stocks, and view an overall market summary through an intuitive and interactive interface.

---

## 🌐 Live Demo

**Frontend:** https://finpulse-hjewkfq6yegwfhmhczmxgv.streamlit.app

**Backend API:** https://finpulse-api-bb16.onrender.com

**API Documentation:** https://finpulse-api-bb16.onrender.com/docs

---

## 🚀 Features

- 📊 Market overview including:
  - Companies tracked
  - Total market capitalization
  - Average P/E ratio
- 🔍 Search and explore individual companies
- 📈 Interactive comparison of multiple stocks
- 🏢 Largest companies by market capitalization
- 💹 Simple valuation indicator (Undervalued / Fairly Valued / Overvalued)
- ☁️ Cloud deployment using Render and Streamlit Community Cloud

---

## 🛠️ Tech Stack

### Frontend
- Streamlit
- Plotly
- Pandas

### Backend
- FastAPI
- Uvicorn
- yfinance

### Database
- Supabase

---

## 📂 Project Structure

```text
FinPulse/
│
├── backend/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── data_fetch.py
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/amoghsjadhav-arch/FinPulse.git
cd FinPulse
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file:

```env
SUPABASE_URL=YOUR_SUPABASE_URL
SUPABASE_KEY=YOUR_SUPABASE_KEY
```

For Streamlit deployment, add the following in **Streamlit Secrets**:

```toml
API_URL = "YOUR_BACKEND_URL"
```

---

## ▶️ Running the Project

### Start the FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

The backend will run on:

```
http://127.0.0.1:8000
```

### Start the Streamlit Frontend

```bash
streamlit run frontend/app.py
```

---

## 📡 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `/` | API status |
| `/stocks` | Returns all tracked companies |
| `/stocks/{ticker}` | Returns details of a specific company |
| `/market-summary` | Returns overall market statistics |

---

## 📊 Data Source

Market data is fetched in real time using the **Yahoo Finance API** through the `yfinance` Python library.

---

## 🚀 Deployment

- **Frontend:** Streamlit Community Cloud
- **Backend:** Render

---

## 📸 Application Highlights

The dashboard includes:

- Market Summary
- Company Explorer
- Largest Companies
- Stock Comparison
- Interactive Charts
- Company Valuation Insights

---

## 👤 Submission Details

**Student ID:** **2025B3PS1012G**

---

## 📄 License

This project was developed as part of the **SoFI AlgoLabs Software Development Assignment**.
