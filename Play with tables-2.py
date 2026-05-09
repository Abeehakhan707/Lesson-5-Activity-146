import sqlite3

database = 'database.sqlite'
conn = sqlite3.connect(database)

print('Connected to database successfully')

import pandas as pd

tables = pd.read_sql("""
SELECT * FROM sqlite_master
WHERE type='table'
""", conn)

print(tables)

matches = pd.read_sql("""
SELECT * FROM Match
""", conn)

print(matches)

result = pd.read_sql("""
SELECT AVG(Win_Margin), Match_Winner
FROM Match
WHERE Season_Id = 9
GROUP BY Match_Winner
ORDER BY AVG(Win_Margin)
""", conn)

print(result)

result2 = pd.read_sql("""
SELECT COUNT(DISTINCT Venue_Id)
FROM Match
WHERE Season_Id = 9
""", conn)

print(result2)

result3 = pd.read_sql("""
SELECT SUM(Win_Margin)
FROM Match
WHERE Season_Id = 9
""", conn)

print(result3)

result4 = pd.read_sql("""
SELECT
    MIN(Win_Margin),
    MAX(Win_Margin),
    AVG(Win_Margin),
    COUNT(DISTINCT Man_of_the_Match)
FROM Match
WHERE Season_Id = 9
""", conn)

print(result4)

conn.close()