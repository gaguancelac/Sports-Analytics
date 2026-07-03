-- 1. Most played tournaments (top 15)
SELECT
    tournament,
    COUNT(*) AS match_count,
    ROUND(AVG(total_goals), 2) AS avg_goals_per_match
FROM matches
GROUP BY tournament
ORDER BY match_count DESC
LIMIT 15;

-- 2. Top 20 teams by total matches played (home + away)
SELECT
    team,
    COUNT(*) AS matches_played
FROM (
    SELECT home_team AS team FROM matches
    UNION ALL
    SELECT away_team AS team FROM matches
) all_teams
GROUP BY team
ORDER BY matches_played DESC
LIMIT 20;

-- 3. Top 20 teams by total goals scored
SELECT
    team,
    SUM(goals) AS total_goals,
    COUNT(*) AS matches_played,
    ROUND(SUM(goals) * 1.0 / COUNT(*), 2) AS goals_per_match
FROM (
    SELECT home_team AS team, home_score AS goals FROM matches
    UNION ALL
    SELECT away_team AS team, away_score AS goals FROM matches
) all_goals
GROUP BY team
ORDER BY total_goals DESC
LIMIT 20;

-- 4. Home advantage: home wins vs away wins vs draws overall
SELECT
    result,
    COUNT(*) AS count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM matches), 1) AS percentage
FROM matches
GROUP BY result
ORDER BY count DESC;

-- 5. Home advantage on neutral vs non-neutral ground
SELECT
    neutral,
    result,
    COUNT(*) AS count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY neutral), 1) AS percentage
FROM matches
GROUP BY neutral, result
ORDER BY neutral, count DESC;

-- 6. Average goals per match by decade
SELECT
    (year / 10) * 10 AS decade,
    COUNT(*) AS matches,
    ROUND(AVG(total_goals), 2) AS avg_goals,
    ROUND(AVG(home_score), 2) AS avg_home_goals,
    ROUND(AVG(away_score), 2) AS avg_away_goals
FROM matches
GROUP BY decade
ORDER BY decade;

-- 7. World Cup matches only: top 10 teams by wins
SELECT
    team,
    COUNT(*) AS wins
FROM (
    SELECT home_team AS team FROM matches
    WHERE tournament = 'FIFA World Cup' AND result = 'home_win'
    UNION ALL
    SELECT away_team AS team FROM matches
    WHERE tournament = 'FIFA World Cup' AND result = 'away_win'
) wc_wins
GROUP BY team
ORDER BY wins DESC
LIMIT 10;

-- 8. Highest scoring matches ever
SELECT
    date,
    home_team,
    away_team,
    home_score,
    away_score,
    total_goals,
    tournament
FROM matches
ORDER BY total_goals DESC
LIMIT 10;

-- 9. Teams with the best win rate (min 50 matches)
SELECT
    team,
    matches_played,
    wins,
    ROUND(wins * 100.0 / matches_played, 1) AS win_rate_pct
FROM (
    SELECT
        team,
        COUNT(*) AS matches_played,
        SUM(CASE WHEN won = 1 THEN 1 ELSE 0 END) AS wins
    FROM (
        SELECT home_team AS team,
               CASE WHEN result = 'home_win' THEN 1 ELSE 0 END AS won
        FROM matches
        UNION ALL
        SELECT away_team AS team,
               CASE WHEN result = 'away_win' THEN 1 ELSE 0 END AS won
        FROM matches
    ) all_results
    GROUP BY team
    HAVING COUNT(*) >= 50
) team_stats
ORDER BY win_rate_pct DESC
LIMIT 20;

-- 10. Most common scorelines
SELECT
    home_score || ' - ' || away_score AS scoreline,
    COUNT(*) AS occurrences,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM matches), 1) AS percentage
FROM matches
GROUP BY scoreline
ORDER BY occurrences DESC
LIMIT 15;