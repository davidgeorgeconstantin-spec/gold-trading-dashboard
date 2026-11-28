# Gold Trading Dashboard

Analiză XAU/USD (aur) cu indicatori tehnici, vizualizări interactive și rapoarte.

![Dashboard Preview](https://via.placeholder.com/800x450/1a1a2e/f0a500?text=XAU%2FUSD+Trading+Dashboard)

## Features
- Descarcă date live de pe Yahoo Finance
- Calculează SMA 20/50, RSI, volatilitate
- Generează grafice candlestick + indicatori
- Salvează date și dashboard HTML

## Screenshots

### Interactive Candlestick Dashboard
![Candlestick Chart](https://via.placeholder.com/800x500/0d1117/58a6ff?text=Candlestick+%2B+SMA+Indicators)

### Sample Output Table
![Data Table](https://via.placeholder.com/800x300/0d1117/3fb950?text=Last+10+Days+with+Indicators)

> Rulează `python src/main.py` și deschide `reports/dashboard.html` pentru capturi reale.

## Tehnologii
Python, pandas, yfinance, plotly

## Rulare
```bash
pip install -r requirements.txt
python src/main.py
```

Dashboard-ul se salvează în `reports/dashboard.html`
