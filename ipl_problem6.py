"""
Number of matches won per team per season in IPL.
"""

import csv
from utils import plot_stacked_bar


def calculate_wins_per_team_per_season(matches_file="matches.csv"):
    """
    Calculate the number of matches won per team per season.

    Args:
        matches_file (str): Path to the matches CSV file.

    Returns:
        dict: Nested dictionary {season: {team: win_count}}.
    """
    wins_per_season = {}

    with open(matches_file, mode="r", encoding="utf-8") as file:
        matches_reader = csv.DictReader(file)

        for match_record in matches_reader:
            season = match_record["season"]
            winner = match_record["winner"]

            if winner:  # skip if no winner (abandoned/no result)
                if season not in wins_per_season:
                    wins_per_season[season] = {}
                wins_per_season[season][winner] = (
                    wins_per_season[season].get(winner, 0) + 1
                )

    return wins_per_season


def execute():
    """
    Run the IPL wins per team per season stacked bar chart.
    """
    matches_file = "matches.csv"
    wins_per_season = calculate_wins_per_team_per_season(matches_file)

    seasons = sorted(wins_per_season.keys())
    teams = sorted(
        {
            team
            for season_data in wins_per_season.values()
            for team in season_data.keys()
        }
    )

    wins_data = {
        team: [wins_per_season.get(season, {}).get(team, 0) for season in seasons]
        for team in teams
    }

    plot_stacked_bar(
        wins_data,
        seasons,
        title="Matches Won per Team per Season in IPL",
        xlabel="Season",
        ylabel="Number of Wins",
        legend_title="Teams",
        save="outputs/plot6.png",
    )


if __name__ == "__main__":
    execute()
