import sqlite3

conn = sqlite3.connect('data/football.db')

queries = [
    ("Most played tournaments",
     "SELECT tournament, COUNT(*) AS match_count, ROUND(AVG(total_goals),2) AS avg_goals FROM matches GROUP BY tournament ORDER BY match_count DESC LIMIT 15"),

    ("Top 20 teams by matches played",
     "SELECT team, COUNT(*) AS matches_played FROM (SELECT home_team AS team FROM matches UNION ALL SELECT away_team AS team FROM matches) GROUP BY team ORDER BY matches_played DESC LIMIT 20"),

    ("Top 20 teams by goals scored",
     "SELECT team, SUM(goals) AS total_goals, COUNT(*) AS matches_played, ROUND(SUM(goals)*1.0/COUNT(*),2) AS goals_per_match FROM (SELECT home_team AS team, home_score AS goals FROM matches UNION ALL SELECT away_team AS team, away_score AS goals FROM matches) GROUP BY team ORDER BY total_goals DESC LIMIT 20"),

    ("Home vs away vs draw overall",
     "SELECT result, COUNT(*) AS count, ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM matches),1) AS percentage FROM matches GROUP BY result ORDER BY count DESC"),

    ("Goals per match by decade",
     "SELECT (year/10)*10 AS decade, COUNT(*) AS matches, ROUND(AVG(total_goals),2) AS avg_goals FROM matches GROUP BY decade ORDER BY decade"),

    ("World Cup wins by team",
     "SELECT team, COUNT(*) AS wins FROM (SELECT home_team AS team FROM matches WHERE tournament='FIFA World Cup' AND result='home_win' UNION ALL SELECT away_team AS team FROM matches WHERE tournament='FIFA World Cup' AND result='away_win') GROUP BY team ORDER BY wins DESC LIMIT 10"),

    ("Highest scoring matches",
     "SELECT date, home_team, away_team, home_score, away_score, total_goals, tournament FROM matches ORDER BY total_goals DESC LIMIT 10"),

    ("Best win rate teams min 50 matches",
     "SELECT team, matches_played, wins, ROUND(wins*100.0/matches_played,1) AS win_rate_pct FROM (SELECT team, COUNT(*) AS matches_played, SUM(CASE WHEN won=1 THEN 1 ELSE 0 END) AS wins FROM (SELECT home_team AS team, CASE WHEN result='home_win' THEN 1 ELSE 0 END AS won FROM matches UNION ALL SELECT away_team AS team, CASE WHEN result='away_win' THEN 1 ELSE 0 END AS won FROM matches) GROUP BY team HAVING COUNT(*) >= 50) ORDER BY win_rate_pct DESC LIMIT 20"),

    ("Most common scorelines",
     "SELECT home_score||' - '||away_score AS scoreline, COUNT(*) AS occurrences FROM matches GROUP BY scoreline ORDER BY occurrences DESC LIMIT 15"),
]

output = []

for i, (title, stmt) in enumerate(queries, 1):
    output.append(f"\n{'='*60}")
    output.append(f"Query {i}: {title}")
    output.append('='*60)
    cur = conn.execute(stmt)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    output.append(' | '.join(cols))
    output.append('-'*60)
    for r in rows:
        output.append(' | '.join(str(x) for x in r))

conn.close()

result_text = '\n'.join(output)
print(result_text)

with open('output/query_results.txt', 'w') as f:
    f.write(result_text)

print("\nDone. Results also saved to output/query_results.txt")