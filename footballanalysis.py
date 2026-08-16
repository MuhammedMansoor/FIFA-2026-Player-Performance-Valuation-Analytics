import pandas as pd
import openpyxl
import numpy as np
from matplotlib import pyplot as plt
from sqlalchemy import create_engine,URL
import seaborn as sns
df=pd.read_csv(r"C:\Users\mcheranakandy\Downloads\fifa2026_player_performance_clean.csv")

#Which columns contain missing values (NaN), and what percentage of totalrecords do they represent?
total_records=len(df)
missing_count=df.isnull().sum()
missing_pct=round((missing_count/total_records*100),1)
missing_df=pd.DataFrame({
            "Column":missing_count.index,
            "Missing Count":missing_count.values,
             "Percentage":missing_pct
})
missing_summary=missing_df[missing_df["Missing Count"]>0].sort_values(by="Percentage",ascending=False)
plt.figure(figsize=(40,20))
plt.bar(missing_summary["Column"],missing_summary["Percentage"],width=0.8,align="edge",color="red",edgecolor="black")
# 1. Title and Axis Labels
plt.title("Missing Data Percentage by Column", fontsize=40, fontweight="bold", pad=15)
plt.xlabel("Column Name", fontsize=25, fontweight="bold")
plt.ylabel("Percentage Missing (%)", fontsize=25, fontweight="bold")
plt.tight_layout()
plt.show()

#How many unique players, clubs, nationalities, and competitions are represented in this dataset?
unique_players = df['player_name'].nunique()
unique_clubs = df['club'].nunique()
unique_nationalities = df['nationality'].nunique()
unique_competitions = df['competition'].nunique()

print(f"Unique Players: {unique_players}")
print(f"Unique Clubs: {unique_clubs}")
print(f"Unique Nationalities: {unique_nationalities}")
print(f"Unique Competitions: {unique_competitions}")

#Which players scored 3 or more goals in a single match, and what was their match rating for those games?

print("Duplicates in player_name + match_id:", df.duplicated(subset=['player_name', 'match_id']).sum())

# Filter for goals >= 3 directly or via groupby
hat_tricks = df[df['goals'] >= 3][['player_name', 'match_id', 'goals', 'match_rating', 'club', 'competition', 'season']]
print("Hat tricks (goals >= 3):")
print(hat_tricks)

try:
    goals_in_match = df.groupby(["player_name","match_id"],as_index=False ).agg(total_scored=('goals','sum'))
    players_scored_three = goals_in_match[goals_in_match["total_scored"]>3]
    print(players_scored_three[["player_name","total_scored"]])
except Exception as e:
    print("User code error:", e)

#Who are the top 10 players with the highest combined total goals and assists across the entire dataset?
df["g+a"]=df["goals"]+df["assists"]
top10=df.groupby("player_name")[["goals","assists","g+a"]].sum().sort_values(by="g+a",ascending=False).head(10)
print(top10)

#What is the average distance_covered_km, tackles, and pass_accuracy_pct for each position?
aver=df.groupby("position").agg(avg_distance_km=('distance_covered_km', 'mean'),
    avg_tackles=('tackles', 'mean'),
    avg_pass_accuracy_pct=('pass_accuracy_pct', 'mean')).round(2).reset_index()
print(aver)
sns.set_theme(style="whitegrid")

# Sort by avg tackles or distance to make it visual
pos_df = aver.sort_values(by='avg_tackles', ascending=False)

fig, axes = plt.subplots(1, 3, figsize=(15, 5), dpi=120)

# 1. Avg Tackles
sns.barplot(data=pos_df, x='position', y='avg_tackles', ax=axes[0], palette='Blues_r', edgecolor='black')
axes[0].set_title('Avg Tackles per Match', fontweight='bold')
axes[0].set_xlabel('Position')
axes[0].set_ylabel('Tackles')

# 2. Avg Distance Covered
pos_dist = aver.sort_values(by='avg_distance_km', ascending=False)
sns.barplot(data=pos_dist, x='position', y='avg_distance_km', ax=axes[1], palette='Greens_r', edgecolor='black')
axes[1].set_title('Avg Distance Covered (km)', fontweight='bold')
axes[1].set_xlabel('Position')
axes[1].set_ylabel('Distance (km)')

# 3. Avg Pass Accuracy
pos_pass = aver.sort_values(by='avg_pass_accuracy_pct', ascending=False)
sns.barplot(data=pos_pass, x='position', y='avg_pass_accuracy_pct', ax=axes[2], palette='Oranges_r', edgecolor='black')
axes[2].set_title('Avg Pass Accuracy (%)', fontweight='bold')
axes[2].set_xlabel('Position')
axes[2].set_ylabel('Pass Accuracy (%)')
axes[2].set_ylim(70, 78)

plt.tight_layout()
plt.savefig('position_profiling.png')
plt.show()

#Which 10 clubs have the highest average player market value
market_value=df.groupby("club").agg(avg_mv=("market_value_eur_m", 'mean')).round(1).sort_values(by="avg_mv", ascending=False).head(10)
print(market_value)

#Create a new column for Goal Contributions per 90 Minutes:o	Filter for players with at least 450 total minutes played. Who is the most effective attacker per 90 minutes?
filtered = (
    df.groupby("player_name")
    .agg(total_goals=('goals', 'sum'), total_assists=('assists', 'sum'), total_minutes=('minutes_played', 'sum'))
    .reset_index()
    .query("total_minutes > 450")
    .assign(**{"contributions per 90 minutes": lambda x: (((x["total_goals"] + x["total_assists"]) / x["total_minutes"]) * 90).round(2)})
    .sort_values(by="contributions per 90 minutes", ascending=False)
    .head(10)
)
print(filtered)

#Is there a correlation between distance covered (distance_covered_km) and match rating (match_rating)?
correlation=df["distance_covered_km"].corr(df["match_rating"])
print(correlation)

#How do yellow cards, red cards, and fouls committed affect a player's average match_rating?
# Check yellow card impact
yellow_impact = df.groupby('yellow_card')['match_rating'].agg(['count', 'mean', 'median', 'std']).reset_index()

# Check red card impact
red_impact = df.groupby('red_card')['match_rating'].agg(['count', 'mean', 'median', 'std']).reset_index()

# Check fouls committed impact (binned or grouped)
fouls_impact = df.groupby('fouls_committed')['match_rating'].agg(['count', 'mean', 'median', 'std']).reset_index()

# Combined card status
def card_status(row):
    if row['red_card']:
        return 'Red Card'
    elif row['yellow_card']:
        return 'Yellow Card'
    else:
        return 'No Card'

df['card_status'] = df.apply(card_status, axis=1)
card_combined = df.groupby('card_status')['match_rating'].agg(['count', 'mean', 'median', 'std']).reset_index()

print("Yellow Card Impact:")
print(yellow_impact)
print("\nRed Card Impact:")
print(red_impact)
print("\nCombined Card Impact:")
print(card_combined)
print("\nFouls Committed Impact:")
print(fouls_impact)

#Create a boxplot or violin plot showing match_rating across different positions (position).
pos_rating_summary = df.groupby('position')['match_rating'].agg(
    count='count',
    mean='mean',
    std='std',
    median='median',
    q25=lambda x: x.quantile(0.25),
    q75=lambda x: x.quantile(0.75)
).round(2).reset_index()

# Order positions by median or mean rating
order = df.groupby('position')['match_rating'].median().sort_values(ascending=False).index

plt.figure(figsize=(12, 6), dpi=120)
sns.set_theme(style="whitegrid")
ax = sns.boxplot(
    data=df,
    x='position',
    y='match_rating',
    order=order,
    palette='Set3',
    boxprops=dict(alpha=0.8),
    showmeans=True,
    meanprops={"marker":"o", "markerfacecolor":"red", "markeredgecolor":"red", "markersize":"5"}
)

plt.title('Distribution of Match Rating Across Playing Positions', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Position', fontsize=12, fontweight='bold', labelpad=10)
plt.ylabel('Match Rating', fontsize=12, fontweight='bold', labelpad=10)

plt.tight_layout()
plt.savefig('match_rating_by_position_boxplot.png')
plt.show()

print(pos_rating_summary)
