#!/usr/bin/env python
# coding: utf-8

# In[52]:


get_ipython().system('pip install -q duckdb pandas')
import duckdb as ddb
import pandas as pd


# In[50]:


df = pd.read_csv('players.csv')


# In[21]:


import duckdb
con = duckdb.connect("nba.duckdb")


con.execute("""
CREATE OR REPLACE TABLE players AS
SELECT * FROM read_csv_auto('database_24_25.csv')
""")

con.execute("SELECT * FROM players LIMIT 5").fetchdf()


# In[24]:


## See what colums exist
con.execute("PRAGMA table_info('players')").fetchdf()
con.execute("SELECT * FROM players LIMIT 5").fetchdf()


# In[26]:


con.execute("SELECT COunt(*) AS n_players FROM players").fetchdf() ## counts the number of players


# In[28]:


con.execute("""
SELECT Tm, COUNT(*) AS n_players
FROM players
GROUP BY Tm
ORDER BY n_players DESC
LIMIT 20
""").fetchdf()


# In[30]:


con.execute("""
SELECT
    AVG("3P%") AS avg_three,
    AVG("FT%") AS avg_freethrow,
FROM players
""").fetchdf()


# In[32]:


con.execute("""
SELECT Player, Tm, "3P%"
FROM players
WHERE Tm = 'LAL'
LIMIT 10
""").fetchdf()


# In[34]:


con.execute("""
SELECT Player, Tm, "3P%"
FROM players
WHERE Tm = 'DEN'
LIMIT 10
""").fetchdf()


# In[44]:


con.execute("""SELECT Player, Tm, CAST("3P%" AS FLOAT) AS ThreePointPct
FROM players
WHERE Tm = 'DEN'
""").fetchdf()


# In[54]:





# In[ ]:




