"""
Extra runs conceded per team in IPL 2016.
"""

import csv
import matplotlib.pyplot as plt


def get_match_ids_for_season(matches_file="matches.csv", season="2016"):
    """
    Extract match IDs for a given season.

    Args:
        matches_file (str): Path to matches CSV file.
        season (str): Season year to filter matches.

    Returns:
        list: Sorted list of match IDs for the given season.
    """
    match_ids = set()

    with open(matches_file, newline="", encoding="utf-8") as csv_file:
        matches_reader = csv.DictReader(csv_file)
        for match_record in matches_reader:
            if match_record["season"] == season:
                match_ids.add(match_record["id"])

    return sorted(match_ids)


def calculate_extra_runs(deliveries_file="deliveries.csv", match_ids=None):
    """
    Calculate extra runs conceded per team for given match IDs.

    Args:
        deliveries_file (str): Path to deliveries CSV file.
        match_ids (list): List of match IDs.

    Returns:
        dict: Mapping of team -> total extra runs conceded.
    """
    extras_by_team = {}

    with open(deliveries_file, newline="", encoding="utf-8") as csv_file:
        deliveries_reader = csv.DictReader(csv_file)

        for delivery_record in deliveries_reader:
            if delivery_record["match_id"] in match_ids:
                bowling_team = delivery_record["bowling_team"]
                extra_runs = int(delivery_record["extra_runs"])

                extras_by_team[bowling_team] = (
                    extras_by_team.get(bowling_team, 0) + extra_runs
                )

    return extras_by_team


def plot_extra_runs(extras_by_team):
    """
    Plot a bar chart of extra runs conceded per team in IPL 2016.

    Args:
        extras_by_team (dict): Mapping of team -> extra runs.
    """
    teams = list(extras_by_team.keys())
    extras = list(extras_by_team.values())

    plt.figure(figsize=(10, 6))
    plt.bar(teams, extras, color="orange")
    plt.xlabel("Team")
    plt.ylabel("Extra Runs")
    plt.title("Extra Runs Conceded per Team in IPL 2016")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def execute():
    """
    Run the IPL 2016 extra runs analysis.
    """
    match_ids_2016 = get_match_ids_for_season(season="2016")
    extras_by_team = calculate_extra_runs(match_ids=match_ids_2016)
    plot_extra_runs(extras_by_team)


if __name__ == "__main__":
    execute()
