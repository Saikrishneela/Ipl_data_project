# ITop 10 Economical Bowlers

import csv
import matplotlib.pyplot as plt

SEASON = "season"
ID = "id"
MATCH_ID = "match_id"
BOWLER = "bowler"
RUNS = "runs"
BATSMAN_RUNS = "batsman_runs"
WIDE_RUNS = "wide_runs"
NOBALL_RUNS = "noball_runs"
BALLS = "balls"


# This function is used to get match IDs for IPL 2015
def ipl_2015_match_ids(matches_file):
    match_ids = set()
    with open(matches_file, encoding='utf-8') as csv_file:
        for reader in csv.DictReader(csv_file):
            if reader[SEASON] == '2015':
                match_ids.add(reader[ID])
    return match_ids


# This function is used to get bowler statistics for IPL 2015
def bowler_stats(deliveries_file, match_ids):
    stats = {}
    with open(deliveries_file, encoding='utf-8') as csv_file:
        for reader in csv.DictReader(csv_file):
            if reader[MATCH_ID] in match_ids:
                bowler = reader[BOWLER]

                # Step 1: Calculate runs given by the bowler
                batsman_runs = int(reader[BATSMAN_RUNS])
                wide_runs = int(reader[WIDE_RUNS])
                noball_runs = int(reader[NOBALL_RUNS])

                runs = batsman_runs + wide_runs + noball_runs

                # Step 2: Legal ball check
                legal_ball = 0 if (wide_runs > 0 or noball_runs > 0) else 1

                # Step 3: Initialize bowler stats
                if bowler not in stats:
                    stats[bowler] = {RUNS: 0, BALLS: 0}

                # Step 4: Update bowler stats
                stats[bowler][RUNS] += runs
                stats[bowler][BALLS] += legal_ball

    return stats


# This function is used to calculate economy rate for each bowler
# Only bowlers with minimum 10 overs (60 balls) will be considered
def calculate_economy(stats):
    economy = {}
    for bowler, s in stats.items():
        if s[BALLS] >= 60:  # Minimum 10 overs condition
            overs = s[BALLS] / 6
            economy[bowler] = round(s[RUNS] / overs, 2)
    return economy


# Get top 10 economical bowlers
def top10_bowlers(economy):
    return dict(sorted(economy.items(), key=lambda x: x[1])[:10])


# Plot the top 10 economical bowlers
def plot_economy_Top_10_bowlers(top10):
    plt.figure(figsize=(12, 6))
    plt.bar(top10.keys(), top10.values(), color='darkorange')
    plt.xlabel('Bowler')
    plt.ylabel('Economy Rate')
    plt.title('Top 10 Economical Bowlers in IPL 2015 (Min 10 Overs)')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    MATCHES_FILE = 'matches.csv'
    DELIVERIES_FILE = 'deliveries.csv'

    MATCH_IDS = ipl_2015_match_ids(MATCHES_FILE)
    STATS = bowler_stats(DELIVERIES_FILE, MATCH_IDS)
    ECONOMY = calculate_economy(STATS)
    TOP_10 = top10_bowlers(ECONOMY)
    plot_economy_Top_10_bowlers(TOP_10)