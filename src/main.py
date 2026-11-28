import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import os

os.makedirs("data", exist_ok=True)
os.makedirs("reports", exist_ok=True)

def get_gold_data(period="1y"):
    df = yf.download("GC=F", period=period, interval="1d")
    df = df.reset_index()
    return df

def add_indicators(df):
    df["SMA_20"] = df["Close"].rolling(20).mean()
    df["SMA_50"] = df["Close"].rolling(50).mean()
    
    delta = df["Close"].diff()
    gain = delta.where(delta > 0, 0).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))
    df["Volatility"] = df["Close"].pct_change().rolling(20).std() * 100
    return df

def plot_dashboard(df):
    fig = go.Figure()
    fig.add_trace(go.Candlestick(
        x=df["Date"], open=df["Open"], high=df["High"],
        low=df["Low"], close=df["Close"], name="Price"
    ))
    fig.add_trace(go.Scatter(x=df["Date"], y=df["SMA_20"], name="SMA 20", line=dict(color="orange")))
    fig.add_trace(go.Scatter(x=df["Date"], y=df["SMA_50"], name="SMA 50", line=dict(color="blue")))
    fig.update_layout(
        title="XAU/USD Trading Dashboard",
        xaxis_rangeslider_visible=False,
        template="plotly_dark"
    )
    fig.write_html("reports/dashboard.html")
    print("Dashboard salvat în reports/dashboard.html")

if __name__ == "__main__":
    print("Descărcare date XAU/USD...")
    df = get_gold_data()
    df = add_indicators(df)
    df.to_csv("data/gold_analysis.csv", index=False)
    print(f"Date salvate: {len(df)} rânduri")
    plot_dashboard(df)
    print("\nUltimele 10 zile:")
    print(df[["Date", "Close", "SMA_20", "RSI", "Volatility"]].tail(10).to_string(index=False))
