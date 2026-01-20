import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Data
try:
    data = pd.read_csv('ipl.csv')
except FileNotFoundError:
    print("Error: 'ipl.csv' not found. Make sure the file is in the same folder.")
    exit()

# 2. Clean Data
data = data.dropna() 

# 3. Calculate Highest Score (Numerical Analysis)
# Note: Standard IPL files usually use 'win_by_runs' or 'runs'. 
# If 'target_runs' gives an error, change it to 'win_by_runs'
if 'target_runs' in data.columns:
    highest_score = data['target_runs'].max()
    print("Highest Target Score:", highest_score)
else:
    print("Column 'target_runs' not found. Using 'win_by_runs' instead.")
    highest_score = data['win_by_runs'].max()
    print("Highest Win Margin (Runs):", highest_score)

# 4. Visualization (The Fix)
# We want to count how many matches each team won
winner_counts = data['winner'].value_counts()

# Now plot the COUNTS, not the raw text
# This creates a bar chart showing which team has the most wins
winner_counts.plot(kind='bar', color='skyblue')

plt.title('Total Wins per Team in IPL History') 
plt.ylabel('Number of Matches Won') 
plt.xlabel('Teams')
plt.show()