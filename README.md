# Gold Trading Dashboard

Analiză XAU/USD (aur) cu indicatori tehnici, vizualizări interactive și rapoarte.

## Live Demo

**[Open Dashboard →](https://davidgeorgeconstantin-spec.github.io/gold-trading-dashboard/)**

> Activează GitHub Pages pentru a publica dashboard-ul HTML.

## Activează GitHub Pages

1. Mergi în Settings → Pages
2. Source: Deploy from a branch
3. Branch: `main` / folder: `/ (root)` sau `/reports`
4. Save

După ce rulezi `python src/main.py`, dashboard-ul se generează în `reports/dashboard.html`.

## Features
- Descarcă date live de pe Yahoo Finance
- Calculează SMA 20/50, RSI, volatilitate
- Generează grafice candlestick + indicatori
- Salvează date și dashboard HTML

## Rulare
```bash
pip install -r requirements.txt
python src/main.py
```
