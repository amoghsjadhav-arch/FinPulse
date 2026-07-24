import yfinance as yf
from supabase import create_client
from datetime import datetime

from dotenv import load_dotenv
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
tickers = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "BHARTIARTL.NS",
    "ICICIBANK.NS", "KOTAKBANK.NS", "LT.NS", "HINDUNILVR.NS", "AXISBANK.NS",
    "ASIANPAINT.NS", "MARUTI.NS", "SUNPHARMA.NS", "TITAN.NS", "BAJFINANCE.NS", 
    "WIPRO.NS", "ULTRACEMCO.NS", "NESTLEIND.NS", "TECHM.NS", "POWERGRID.NS"
]

def fetch_and_store():
    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            info = stock.info

            data = {
                "ticker": ticker.replace(".NS", ""),
                "company_name": info.get("longName", "N/A"),
                "price": info.get("currentPrice") or info.get("regularMarketPrice"),
                "market_cap": info.get("marketCap"),
                "pe_ratio": info.get("trailingPE"),
                "eps": info.get("trailingEps"),

                "sector": info.get("sector"),
                "industry": info.get("industry"),
                "fifty_two_week_high": info.get("fiftyTwoWeekHigh"),
                "fifty_two_week_low": info.get("fiftyTwoWeekLow"),
                "volume": info.get("volume"),
                
                "last_updated": datetime.utcnow().isoformat()
            }

            supabase.table("stocks").upsert(data, on_conflict="ticker").execute()
            print(f"Stored {ticker}")

        except Exception as e:
            print(f"Error with {ticker}: {e}")

if __name__ == "__main__":
    fetch_and_store()