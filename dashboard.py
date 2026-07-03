import sqlite3
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Load data
conn = sqlite3.connect('data/football.db')
df = pd.read_sql("SELECT * FROM matches", conn)
conn.close()

# ── Data prep 

# 1. Home/Away/Draw counts
result_counts = df["result"].value_counts()

# 2. Goals per decade
df["decade"] = (df["year"] // 10) * 10
decade_avg = df.groupby("decade")["total_goals"].mean().reset_index()

# 3. Top 15 teams by win rate (min 50 matches)
all_results = pd.concat([
    df[["home_team", "result"]].rename(columns={"home_team": "team"}).assign(
        won=(df["result"] == "home_win").astype(int)),
    df[["away_team", "result"]].rename(columns={"away_team": "team"}).assign(
        won=(df["result"] == "away_win").astype(int))
])
win_rate = (all_results.groupby("team")
    .agg(matches=("won", "count"), wins=("won", "sum"))
    .query("matches >= 50")
    .assign(win_rate=lambda x: round(x["wins"] / x["matches"] * 100, 1))
    .sort_values("win_rate", ascending=False)
    .head(15))

# 4. World Cup wins
wc = df[df["tournament"] == "FIFA World Cup"]
wc_wins = pd.concat([
    wc[wc["result"] == "home_win"]["home_team"],
    wc[wc["result"] == "away_win"]["away_team"]
]).value_counts().head(10)

# 5. Top scorelines
df = df.dropna(subset=["home_score", "away_score"])
df["scoreline"] = df["home_score"].astype(int).astype(str) + " - " + df["away_score"].astype(int).astype(str)
scorelines = df["scoreline"].value_counts().head(10)

# 6. Matches per year
matches_per_year = df.groupby("year").size().reset_index(name="matches")

# ── Build dashboard 

fig = make_subplots(
    rows=3, cols=2,
    subplot_titles=(
        "Home vs Away vs Draw (All Matches)",
        "Average Goals Per Match by Decade",
        "Top 15 Teams by Win Rate (min 50 matches)",
        "FIFA World Cup Wins — Top 10 Teams",
        "Most Common Scorelines",
        "International Matches Played Per Year",
    ),
    specs=[
        [{"type": "pie"}, {"type": "xy"}],
        [{"type": "xy"}, {"type": "xy"}],
        [{"type": "xy"}, {"type": "xy"}],
    ],
    vertical_spacing=0.12,
    horizontal_spacing=0.1,
)

# Chart 1: Result breakdown (pie)
fig.add_trace(go.Pie(
    labels=["Home Win", "Away Win", "Draw"],
    values=[result_counts.get("home_win", 0),
            result_counts.get("away_win", 0),
            result_counts.get("draw", 0)],
    marker_colors=["#2ecc71", "#e74c3c", "#95a5a6"],
    textinfo="label+percent",
    hole=0.3,
), row=1, col=1)

# Chart 2: Goals per decade (line)
fig.add_trace(go.Scatter(
    x=decade_avg["decade"],
    y=decade_avg["total_goals"],
    mode="lines+markers",
    line=dict(color="#3498db", width=2.5),
    marker=dict(size=7),
    fill="tozeroy",
    fillcolor="rgba(52,152,219,0.1)",
    name="Avg Goals",
), row=1, col=2)

# Chart 3: Win rate bar (horizontal)
fig.add_trace(go.Bar(
    x=win_rate["win_rate"],
    y=win_rate.index,
    orientation="h",
    marker_color="#9b59b6",
    text=win_rate["win_rate"].astype(str) + "%",
    textposition="outside",
    name="Win Rate",
), row=2, col=1)

# Chart 4: World Cup wins
fig.add_trace(go.Bar(
    x=wc_wins.index,
    y=wc_wins.values,
    marker_color="#e67e22",
    text=wc_wins.values,
    textposition="outside",
    name="WC Wins",
), row=2, col=2)

# Chart 5: Scorelines
fig.add_trace(go.Bar(
    x=scorelines.values[::-1],
    y=scorelines.index[::-1],
    orientation="h",
    marker_color="#1abc9c",
    text=scorelines.values[::-1],
    textposition="outside",
    name="Scorelines",
), row=3, col=1)

# Chart 6: Matches per year
fig.add_trace(go.Scatter(
    x=matches_per_year["year"],
    y=matches_per_year["matches"],
    mode="lines",
    line=dict(color="#e74c3c", width=1.5),
    fill="tozeroy",
    fillcolor="rgba(231,76,60,0.1)",
    name="Matches/Year",
), row=3, col=2)

# ── Layout 

fig.update_layout(
    title=dict(
        text="<b>International Football Analysis Dashboard</b><br>"
             "<sup>49,498 matches · 1872 to present · martj42/international_results</sup>",
        x=0.5,
        font=dict(size=20),
    ),
    height=1100,
    showlegend=False,
    paper_bgcolor="#f8f9fa",
    plot_bgcolor="#ffffff",
    font=dict(family="Arial", size=11),
)

fig.update_xaxes(showgrid=True, gridcolor="#eeeeee")
fig.update_yaxes(showgrid=True, gridcolor="#eeeeee")

# Save as interactive HTML
fig.write_html("output/dashboard.html")
print("Dashboard saved to output/dashboard.html")
print("Open that file in your browser to view it.")