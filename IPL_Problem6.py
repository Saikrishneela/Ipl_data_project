"""
Number of matches won per team per year in IPL.
"""
import csv
from utils import plot_stacked_bar

def calculate_wins_per_team_per_year(matches_file):
    """
    Calculate number of matches won per team per year.
    """
    wins_per_year = {}
    with open(matches_file, mode="r", encoding="utf-8") as file:
        matches_reader = csv.DictReader(file)
        for match in matches_reader:
            season = match["season"]
            winner = match["winner"]
            if winner:
                if season not in wins_per_year:
                    wins_per_year[season] = {}
                wins_per_year[season][winner] = wins_per_year[season].get(winner, 0) + 1
    return wins_per_year

def execute():
    """
    Main function to run the task.
    """
    matches_file = "matches.csv"
    wins_per_year = calculate_wins_per_team_per_year(matches_file)
    seasons = sorted(wins_per_year.keys())
    teams = sorted(
        {team for season_data in wins_per_year.values() for team in season_data.keys()}
    )
    data = {}
    for team in teams:
        data[team] = [wins_per_year.get(season, {}).get(team, 0) for season in seasons]
    plot_stacked_bar(
        data,
        seasons,
        title="Matches Won per Team per Year in IPL",
        xlabel="Season",
        ylabel="Number of Wins",
        legend_title="",
        save="outputs/plot6.png",
    )


if __name__ == "__main__":
    execute()