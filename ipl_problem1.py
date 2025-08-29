"""
Extra Runs Conceded per Team in IPL 2016.
"""
import csv
import matplotlib.pyplot as plt


SEASON = "season"
YEAR = "2016"
BOWLING_TEAM = "bowling_team"
EXTRAS = "extra_runs"
MATCH_ID = "id"
DELIVERIES_MATCH_ID = "match_id"


def get_match_ids_for_year(matches_file="matches.csv", year=YEAR):
    """
    Collect match IDs for the given year.

    Args:
        matches_file (str): Path to matches CSV file.
        year (str): IPL season year.

    Returns:
        list: Sorted list of match IDs for the given year.
    """
    match_ids = set()

    with open(matches_file, newline="", encoding="utf-8") as csv_file:
        matches_reader = csv.DictReader(csv_file)
        for match_record in matches_reader:
            if match_record[SEASON] == year:
                match_ids.add(match_record[MATCH_ID])

    return sorted(match_ids)


def calculate_extra_runs(deliveries_file="deliveries.csv", match_ids=None):
    """
    Calculate total extra runs conceded per team for the given match IDs.

    Args:
        deliveries_file (str): Path to deliveries CSV file.
        match_ids (list): List of match IDs to include.

    Returns:
        dict: Mapping of team -> total extra runs conceded.
    """
    extras_by_team = {}

    with open(deliveries_file, newline="", encoding="utf-8") as csv_file:
        deliveries_reader = csv.DictReader(csv_file)

        for delivery_record in deliveries_reader:
            if delivery_record[DELIVERIES_MATCH_ID] in match_ids:
                team = delivery_record[BOWLING_TEAM]
                extras = int(delivery_record[EXTRAS])

                extras_by_team[team] = extras_by_team.get(team, 0) + extras

    return extras_by_team


def plot_extra_runs(extras_by_team):
    """
    Plot a bar chart of extra runs conceded per team.

    Args:
        extras_by_team (dict): Mapping of team -> extra runs conceded.
    """
    teams = list(extras_by_team.keys())
    extras = list(extras_by_team.values())

    plt.figure(figsize=(10, 6))
    plt.bar(teams, extras, color="orange")
    plt.xlabel("Team")
    plt.ylabel("Extra Runs")
    plt.title(f"Extra Runs Conceded per Team in {YEAR}")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def execute():
    """
    Run the full pipeline: get match IDs, calculate extra runs, and plot.
    """
    match_ids_2016 = get_match_ids_for_year()
    extras_by_team = calculate_extra_runs(match_ids=match_ids_2016)
    plot_extra_runs(extras_by_team)


if __name__ == "__main__":
    execute()
