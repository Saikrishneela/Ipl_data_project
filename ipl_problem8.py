"""
Top 10 economical bowlers in IPL 2015.
"""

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


def get_match_ids_for_season(matches_file="matches.csv", season="2015"):
    """
    Get match IDs for a given IPL season.

    Args:
        matches_file (str): Path to matches CSV file.
        season (str): Season year (e.g., "2015").

    Returns:
        set: Match IDs belonging to the given season.
    """
    match_ids = set()

    with open(matches_file, encoding="utf-8") as csv_file:
        matches_reader = csv.DictReader(csv_file)
        for match_record in matches_reader:
            if match_record[SEASON] == season:
                match_ids.add(match_record[ID])

    return match_ids


def calculate_bowler_stats(deliveries_file="deliveries.csv", match_ids=None):
    """
    Calculate runs conceded and balls bowled by each bowler.

    Args:
        deliveries_file (str): Path to deliveries CSV file.
        match_ids (set): Set of match IDs for the season.

    Returns:
        dict: Mapping {bowler: {RUNS: total_runs, BALLS: total_balls}}.
    """
    stats = {}

    with open(deliveries_file, encoding="utf-8") as csv_file:
        deliveries_reader = csv.DictReader(csv_file)

        for delivery_record in deliveries_reader:
            if delivery_record[MATCH_ID] in match_ids:
                bowler = delivery_record[BOWLER]

                batsman_runs = int(delivery_record[BATSMAN_RUNS])
                wide_runs = int(delivery_record[WIDE_RUNS])
                noball_runs = int(delivery_record[NOBALL_RUNS])

                runs_conceded = batsman_runs + wide_runs + noball_runs
                legal_ball = 0 if (wide_runs > 0 or noball_runs > 0) else 1

                if bowler not in stats:
                    stats[bowler] = {RUNS: 0, BALLS: 0}

                stats[bowler][RUNS] += runs_conceded
                stats[bowler][BALLS] += legal_ball

    return stats


def calculate_economy_rate(stats):
    """
    Calculate economy rate for each bowler (min 10 overs).

    Args:
        stats (dict): Bowler statistics.

    Returns:
        dict: Mapping {bowler: economy_rate}.
    """
    economy_rate = {}

    for bowler, values in stats.items():
        if values[BALLS] >= 60:  # Minimum 10 overs
            overs = values[BALLS] / 6
            economy_rate[bowler] = round(values[RUNS] / overs, 2)

    return economy_rate


def get_top_economical_bowlers(economy_rate, top_n=10):
    """
    Get top N bowlers with the lowest economy rate.

    Args:
        economy_rate (dict): Mapping {bowler: economy_rate}.
        top_n (int): Number of bowlers to select.

    Returns:
        dict: Sorted mapping of top economical bowlers.
    """
    return dict(sorted(economy_rate.items(), key=lambda x: x[1])[:top_n])


def plot_top_economical_bowlers(top_bowlers):
    """
    Plot a bar chart of top economical bowlers.

    Args:
        top_bowlers (dict): Mapping {bowler: economy_rate}.
    """
    plt.figure(figsize=(12, 6))
    plt.bar(top_bowlers.keys(), top_bowlers.values(), color="darkorange")
    plt.xlabel("Bowler")
    plt.ylabel("Economy Rate")
    plt.title("Top 10 Economical Bowlers in IPL 2015 (Min 10 Overs)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def execute():
    """
    Run the IPL 2015 top economical bowlers analysis.
    """
    matches_file = "matches.csv"
    deliveries_file = "deliveries.csv"

    match_ids_2015 = get_match_ids_for_season(matches_file, season="2015")
    bowler_statistics = calculate_bowler_stats(deliveries_file, match_ids_2015)
    economy_rate = calculate_economy_rate(bowler_statistics)
    top_bowlers = get_top_economical_bowlers(economy_rate, top_n=10)

    plot_top_economical_bowlers(top_bowlers)


if __name__ == "__main__":
    execute()
