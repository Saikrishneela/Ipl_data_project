import csv
import matplotlib.pyplot as plt


def calculate_matches_per_season(matches_file="matches.csv"):
    """
    Count the number of matches played per season.

    Args:
        matches_file (str): Path to the matches CSV file.

    Returns:
        dict: Mapping of season -> number of matches.
    """
    matches_per_season = {}

    with open(matches_file, newline="", encoding="utf-8") as csv_file:
        matches_reader = csv.DictReader(csv_file)
        for match_record in matches_reader:
            season = match_record["season"]
            matches_per_season[season] = matches_per_season.get(season, 0) + 1

    return matches_per_season


def plot_matches_per_season(matches_per_season):
    """
    Plot a bar chart showing matches played per IPL season.

    Args:
        matches_per_season (dict): Mapping of season -> number of matches.
    """
    seasons = list(matches_per_season.keys())
    matches_counts = list(matches_per_season.values())

    plt.figure(figsize=(10, 6))
    plt.bar(seasons, matches_counts, color="red")
    plt.xlabel("Season")
    plt.ylabel("Number of Matches")
    plt.title("Number of Matches Played per IPL Season")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def execute():
    """
    Run the IPL matches per season analysis.
    """
    matches_per_season = calculate_matches_per_season()
    plot_matches_per_season(matches_per_season)


if __name__ == "__main__":
    execute()
#
