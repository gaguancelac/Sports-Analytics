# Sports Analytics — International Football Dashboard

A SQL + Python analysis of 49,498 international football matches from 1872 to present,
with an interactive Plotly dashboard visualizing 150 years of the game.

## Live Dashboard
Open `output/dashboard.html` in any browser for the full interactive dashboard.

## Dataset
**Source:** martj42/international_results (GitHub)
- 49,498 matches from 1872 to present
- Columns: date, home/away team, scores, tournament, city, country, neutral ground flag

## Tools Used
- **SQL (SQLite)** — 9 analytical queries
- **Python** — pandas, matplotlib, seaborn, plotly
- **Jupyter Notebook** — static charts and analysis
- **Plotly** — interactive dashboard

## Key Findings
- **Home advantage is significant** — home teams win 49% of matches vs only 28.2%
  for away teams across nearly 50,000 matches
- **Goals per match have fallen dramatically** — from 5.59 avg in the 1880s to 2.70
  today, reflecting 150 years of defensive tactical evolution
- **Brazil leads all-time World Cup wins** with 79, followed by Germany (70) —
  a large gap to every other nation
- **Brazil also has the best win rate** of any major nation at 63.4% across 1,064 matches
- **The most common scoreline is 1-0** (5,103 times, ~10% of all matches)
- **Australia 31-0 American Samoa (2001)** is the highest scoring match ever recorded,
  during FIFA World Cup qualification
- **Jersey tops the overall win rate table at 65.1%** but plays mostly against
  other small island teams — context matters when interpreting win rates

## Dashboard Preview
The interactive dashboard includes:
- Home vs Away vs Draw breakdown (donut chart)
- Average goals per match by decade (1872–present)
- Top 15 teams by win rate (min 50 matches)
- FIFA World Cup wins — top 10 teams
- Most common scorelines
- International matches played per year