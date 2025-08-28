import matplotlib.pyplot as plt
import csv

# Constants
BATTING_TEAM   = 'batting_team'
BATSMAN        = 'batsman'
BATSMAN_RUNS   = 'batsman_runs'
RCB_TEAM       = 'Royal Challengers Bangalore'


def calculate_top_10_batsmen(file_path, team_name):
    """
    Return a dictionary of top 10 run-scorers for the given team.
    Reads the CSV file once and computes runs directly.
    """
    total_runs = {}

    with open(file_path, encoding="utf-8") as csv_file:
        deliveries_reader = csv.DictReader(csv_file)

        for delivery in deliveries_reader:
            if delivery[BATTING_TEAM] == team_name:
                batsman = delivery[BATSMAN]
                runs    = int(delivery[BATSMAN_RUNS])

                # Update runs in a single pass
                total_runs[batsman] = total_runs.get(batsman, 0) + runs

    # Sort and return top 10
    sorted_runs      = sorted(total_runs.items(), key=lambda x: x[1], reverse=True)
    top_10_runs      = sorted_runs[:10]
    top_10_runs_dict = dict(top_10_runs)

    return top_10_runs_dict


def plot_top_10_batsmen(runs_dict, team_name):
    """
    Plot a bar chart of top 10 batsmen by total runs for the given team.
    """
    batsmen = list(runs_dict.keys())
    runs    = list(runs_dict.values())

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
    top_10_batsman_scores = calculate_top_10_batsmen("deliveries.csv", RCB_TEAM)
    plot_top_10_batsmen(top_10_batsman_scores, RCB_TEAM)


if __name__ == "__main__":
    execute()