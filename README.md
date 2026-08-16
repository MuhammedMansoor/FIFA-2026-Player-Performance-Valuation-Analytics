# FIFA-2026-Player-Performance-Valuation-Analytics
An exploratory data science project analyzing player match performance, positional profiles, disciplinary impacts, per-90 offensive efficiency, and market valuation dynamics.


## 📌 Project Overview
This project conducts quantitative analysis on football player performance metrics from the `fifa2026_player_performance_clean.csv` dataset. The analysis covers:
1. **Positional Profiling:** Comparing work rate, passing efficiency, and defensive metrics across positions.
2. **Per-90 Efficiency Metrics:** Normalizing goal contributions per 90 minutes to identify top-performing attackers with graeter than 450 minutes played.
3. **Disciplinary Impact:** Quantifying the effect of yellow cards, red cards, and fouls on average match ratings.
4. **Rating Distributions:** Evaluating rating variance across playing roles using box plots and violin plots.
5. **Valuation Trends:** Mapping player market value (€M) against age and position.

## 📊 Key Findings

* **Positional Defensive & Passing Profiles:**
  * Fullbacks (**LB** and **RB**) record the highest average tackles per match (**2.32** and **2.22**).
  * Left Backs (**LB**) lead in average passing accuracy at **75.66%**, followed closely by wingers and central midfielders.
* **Top Per-90 Attackers (> 450$ Total Minutes):**
  * **Malik Tillman** and **Riyad Mahrez** lead all attackers with **1.02 goal contributions per 90 minutes**.
  * **Marcus Thuram** (1.01 p90) and **Lautaro Martinez** (1.00 p90) round out the top four.
* **Disciplinary Rating Penalties:**
  * **Red Cards:** Inflict a severe rating drop of **-1.72 points** (mean rating falls from 6.15 to 4.43).
  * **Yellow Cards:** Cause a minor reduction of **-0.22 points** (mean rating of 5.93).
  * **Fouls Committed:** Match ratings remain steady up to 2 fouls, but drop significantly when committing **4+ fouls** in a match.
  

