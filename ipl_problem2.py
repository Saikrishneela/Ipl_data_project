"""
Top 10 batsmen for Royal Challengers Bangalore (RCB) in IPL.
"""

import csv
import matplotlib.pyplot as plt


BATTING_TEAM = "batting_team"
BATSMAN = "batsman"
BATSMAN_RUNS = "batsman_runs"
RCB_TEAM = "Royal Challengers Bangalore"


def calculate_top_10_batsmen(file_path, team_name):
    """
    Calculate top 10 run-scorers for the given team.

    Args:
        file_path (str): Path to deliveries CSV file.
        team_name (str): Name of the team to filter by.

    Returns:
        dict: Top 10 batsmen {batsman_name: total_runs}.
    """
    total_runs = {}

    with open(file_path, encoding="utf-8") as csv_file:
        deliveries_reader = csv.DictReader(csv_file)

        for delivery_record in deliveries_reader:
            if delivery_record[BATTING_TEAM] == team_name:
                batsman = delivery_record[BATSMAN]
                runs = int(delivery_record[BATSMAN_RUNS])
                total_runs[batsman] = total_runs.get(batsman, 0) + runs

    # Sort descending and take top 10
    top_10_sorted = sorted(total_runs.items(), key=lambda x: x[1], reverse=True)[:10]

    return dict(top_10_sorted)


def plot_top_10_batsmen(runs_dict, team_name):
    """
    Plot a bar chart of top 10 batsmen by total runs for the given team.

    Args:
        runs_dict (dict): Mapping {batsman_name: total_runs}.
        team_name (str): Team name for chart title.
    """
    batsmen = list(runs_dict.keys())
    runs = list(runs_dict.values())

    plt.figure(figsize=(10, 6))
    plt.bar(batsmen, runs, color="red")
    plt.xlabel("Batsman")
    plt.ylabel("Runs")
    plt.title(f"Top 10 Batsmen for {team_name} in IPL")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def execute():
    """Run the pipeline: calculate and plot top 10 batsmen for RCB."""
    top_10_batsmen = calculate_top_10_batsmen("deliveries.csv", RCB_TEAM)
    plot_top_10_batsmen(top_10_batsmen, RCB_TEAM)


if __name__ == "__main__":
    execute()
