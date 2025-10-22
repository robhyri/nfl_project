#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().system('pip install nfl_data_py')


# In[14]:


import pandas as pd

df = pd.read_csv("team_stats_2003_2023.csv")
df.head()


# In[16]:


df[df['year'] == 2023]


# In[34]:


target = 'wins'


# In[10]:


features = [
    'year', 'team', 'wins',
    'points', 'points_opp', 'points_diff', 'mov',
    'total_yards', 'turnovers',
    'pass_yds', 'pass_td', 'pass_int',
    'rush_yds', 'rush_td',
    'score_pct', 'turnover_pct', 'exp_pts_tot'
]


# In[20]:


df_filtered = df[features]

train_data = df_filtered[df_filtered['year'] < 2023]

data_2023 = df_filtered[df_filtered['year'] == 2023]


# In[34]:


train_data = train_data.sort_values(by = ['team', 'year'])
train_data['next_year_wins'] = train_data.groupby('team')['wins'].shift(-1)
train_data = train_data.dropna(subset = ['next_year_wins'])


# In[36]:


x = train_data.drop(columns = ['year', 'team', 'wins', 'next_year_wins']) #input data
y = train_data['next_year_wins'] #output data


# In[40]:


from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)


# In[72]:


from sklearn.ensemble import RandomForestRegressor #makes trees to predict 
from sklearn.metrics import mean_absolute_error

model = RandomForestRegressor(random_state=32)
model.fit(x_train, y_train)

y_pred = model.predict(x_test)
print("MAE:", mean_absolute_error(y_test, y_pred))


# In[48]:


X_2023 = data_2023.drop(columns=['year', 'team', 'wins']) #gives input features
predicted_2024_wins = model.predict(X_2023)

# Attach predictions back to team names
data_2023 = data_2023.copy()
data_2023['predicted_2024_wins'] = predicted_2024_wins

# Sort by predicted wins
data_2023[['team', 'wins', 'predicted_2024_wins']].sort_values(by='predicted_2024_wins', ascending=False)


# In[50]:


import matplotlib.pyplot as plt

plt.figure(figsize=(10,6))
teams = data_2023['team']
plt.barh(teams, data_2023['predicted_2024_wins'])
plt.xlabel('Predicted Wins (2024)')
plt.title('NFL Team Win Predictions for 2024 Season')
plt.gca().invert_yaxis()
plt.show()


# In[ ]:




