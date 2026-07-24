from fastapi import FastAPI
from backend.database import supabase

app = FastAPI(title="FinPulse API")


@app.get("/")
def home():
    return {"message": "FinPulse API is running"}


@app.get("/stocks")
def get_stocks():
    response = supabase.table("stocks").select("*").execute()
    return response.data


@app.get("/stocks/{ticker}")
def get_stock(ticker: str):
    response = (
        supabase.table("stocks")
        .select("*")
        .eq("ticker", ticker.upper())
        .execute()
    )

    if not response.data:
        return {"error": "Stock not found"}

    return response.data[0]


@app.get("/market-summary")
def market_summary():
    response = supabase.table("stocks").select("*").execute()

    stocks = response.data

    total_market_cap = sum(stock["market_cap"] or 0 for stock in stocks)
    valid_pe = [stock["pe_ratio"] for stock in stocks if stock["pe_ratio"] is not None]

    avg_pe = sum(valid_pe) / len(valid_pe) if valid_pe else 0

    return {
        "companies_tracked": len(stocks),
        "total_market_cap": total_market_cap,
        "average_pe": round(avg_pe, 2)
    }