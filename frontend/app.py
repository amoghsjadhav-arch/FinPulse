import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"


# -----------------------------
# Helper Functions
# -----------------------------
def format_market_cap(value):
    if value is None:
        return "N/A"

    if value >= 1e12:
        return f"₹{value/1e12:.2f} L Cr"
    elif value >= 1e10:
        return f"₹{value/1e7:.2f} Cr"
    elif value >= 1e7:
        return f"₹{value/1e5:.2f} L"
    else:
        return f"₹{value:,.0f}"


# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="FinPulse",
    page_icon="📈",
    layout="wide"
)

st.title("📈 FinPulse")
st.caption("Real-time Stock Market Analytics Dashboard • FastAPI • Supabase • Yahoo Finance")

st.divider()


# -----------------------------
# Fetch Data
# -----------------------------
summary = requests.get(f"{API_URL}/market-summary").json()
stocks = requests.get(f"{API_URL}/stocks").json()

raw_df = pd.DataFrame(stocks)
display_df = raw_df.copy()

display_df["market_cap"] = display_df["market_cap"].apply(format_market_cap)

display_df["price"] = display_df["price"].apply(
    lambda x: f"₹{x:,.2f}" if pd.notna(x) else "N/A"
)

display_df["pe_ratio"] = display_df["pe_ratio"].apply(
    lambda x: f"{x:.2f}" if pd.notna(x) else "N/A"
)


# =============================
# MARKET OVERVIEW
# =============================

st.header("Market Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Companies",
        summary["companies_tracked"]
    )

with col2:
    st.metric(
        "Average P/E",
        f"{summary['average_pe']:.2f}"
    )

with col3:
    st.metric(
        "Total Market Cap",
        format_market_cap(summary["total_market_cap"])
    )

st.divider()


# =============================
# TRACKED COMPANIES
# =============================

st.header("Tracked Companies")

search = st.text_input(
    "Search by company or ticker"
)

if search:
    display_df = display_df[
        display_df["company_name"].str.contains(
            search,
            case=False,
            na=False
        )
        |
        display_df["ticker"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

display_df = display_df[
    [
        "ticker",
        "company_name",
        "sector",
        "price",
        "pe_ratio",
        "market_cap",
    ]
]

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

st.divider()


# =============================
# COMPANY EXPLORER
# =============================

st.header("Company Explorer")

selected = st.selectbox(
    "Select a Company",
    raw_df["ticker"].tolist()
)

company = requests.get(
    f"{API_URL}/stocks/{selected}"
).json()

left, right = st.columns(2)

with left:

    st.metric(
        "Current Price",
        f"₹{company['price']:,.2f}"
        if company["price"] else "N/A"
    )

    st.metric(
        "Market Cap",
        format_market_cap(company["market_cap"])
    )

    st.metric(
        "P/E Ratio",
        f"{company['pe_ratio']:.2f}"
        if company["pe_ratio"] else "N/A"
    )

with right:

    st.metric(
        "52 Week High",
        f"₹{company['fifty_two_week_high']:,.2f}"
        if company["fifty_two_week_high"] else "N/A"
    )

    st.metric(
        "52 Week Low",
        f"₹{company['fifty_two_week_low']:,.2f}"
        if company["fifty_two_week_low"] else "N/A"
    )

st.markdown(f"## {company['company_name']} ({company['ticker']})")

info1, info2 = st.columns(2)

with info1:
    st.write(f"**Sector:** {company['sector']}")

with info2:
    st.write(f"**Industry:** {company['industry']}")

pe = company["pe_ratio"]

if pe is None:
    st.info("Valuation data unavailable")

elif pe < 20:
    st.success("Valuation: Undervalued")

elif pe < 35:
    st.warning("Valuation: Fairly Valued")

else:
    st.error("Valuation: Expensive")

st.divider()

# =============================
# LARGEST COMPANIES
# =============================

st.header("Top 5 Companies by Market Cap")

top_display = (
    raw_df.sort_values("market_cap", ascending=False)
    .head(5)
    .copy()
)

top_display["market_cap"] = top_display["market_cap"].apply(format_market_cap)
top_display["price"] = top_display["price"].apply(
    lambda x: f"₹{x:,.2f}" if pd.notna(x) else "N/A"
)

st.dataframe(
    top_display[
        [
            "company_name",
            "market_cap",
            "price",
        ]
    ],
    use_container_width=True,
    hide_index=True
)

st.divider()


# =============================
# COMPARE COMPANIES
# =============================

st.header("Compare Companies")

left, right = st.columns(2)

with left:
    company1 = st.selectbox(
        "Company 1",
        raw_df["ticker"],
        key="company1"
    )

with right:
    company2 = st.selectbox(
        "Company 2",
        raw_df["ticker"],
        index=1,
        key="company2"
    )

c1 = requests.get(f"{API_URL}/stocks/{company1}").json()
c2 = requests.get(f"{API_URL}/stocks/{company2}").json()

comparison = pd.DataFrame({
    "Metric": [
        "Current Price",
        "Market Cap",
        "P/E Ratio",
        "Sector",
        "52 Week High",
        "52 Week Low"
    ],
    company1: [
        f"₹{c1['price']:,.2f}" if c1["price"] else "N/A",
        format_market_cap(c1["market_cap"]),
        f"{c1['pe_ratio']:.2f}" if c1["pe_ratio"] else "N/A",
        c1["sector"],
        f"₹{c1['fifty_two_week_high']:,.2f}" if c1["fifty_two_week_high"] else "N/A",
        f"₹{c1['fifty_two_week_low']:,.2f}" if c1["fifty_two_week_low"] else "N/A",
    ],
    company2: [
        f"₹{c2['price']:,.2f}" if c2["price"] else "N/A",
        format_market_cap(c2["market_cap"]),
        f"{c2['pe_ratio']:.2f}" if c2["pe_ratio"] else "N/A",
        c2["sector"],
        f"₹{c2['fifty_two_week_high']:,.2f}" if c2["fifty_two_week_high"] else "N/A",
        f"₹{c2['fifty_two_week_low']:,.2f}" if c2["fifty_two_week_low"] else "N/A",
    ]
})

st.dataframe(
    comparison,
    use_container_width=True,
    hide_index=True
)

st.divider()


# =============================
# MARKET INSIGHTS
# =============================

st.header("Market Insights")

left, right = st.columns(2)

with left:

    top10 = raw_df.sort_values(
        "market_cap",
        ascending=False
    ).head(10)

    fig = px.bar(
        top10,
        x="company_name",
        y="market_cap",
        color="sector",
        title="Top 10 Companies by Market Cap"
    )

    fig.update_layout(
        template="plotly_dark",
        height=430,
        title_x=0.05,
        xaxis_title="",
        yaxis_title="Market Cap",
        showlegend=False,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    fig.update_yaxes(tickformat=".2s")

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>Market Cap: %{y:.2s}<extra></extra>"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


with right:

    sector_counts = (
        raw_df["sector"]
        .value_counts()
        .reset_index()
    )

    sector_counts.columns = [
        "sector",
        "count"
    ]

    fig2 = px.pie(
        sector_counts,
        names="sector",
        values="count",
        hole=0.45,
        title="Sector Distribution"
    )

    fig2.update_layout(
        template="plotly_dark",
        height=430,
        title_x=0.1,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    fig2.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.divider()

st.caption(
    "Built with ❤️ using FastAPI • Streamlit • Supabase • Yahoo Finance"
)