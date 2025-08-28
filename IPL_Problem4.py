"""
Stacked chart of matches played by team by season.
"""
import csv
from utils import plot_stacked_bar

def calculate_matches_by_team_season(matches_file):
    """
    Calculate the number of matches played by each team in each season.
    """
    matches_by_season = {}
    with open(matches_file, mode="r", encoding="utf-8") as file:
        matches_reader = csv.DictReader(file)
        for match in matches_reader:
            season = match["season"]
            team1 = match["team1"]
            team2 = match["team2"]
            if season not in matches_by_season:
                matches_by_season[season] = {}
            for team in (team1, team2):
                matches_by_season[season][team] = (
                    matches_by_season[season].get(team, 0) + 1
                )
    return matches_by_season

def execute():
    """
    Main function to run the task.
    """
    matches_file = "matches.csv"
    matches_by_season = calculate_matches_by_team_season(matches_file)

    seasons = sorted(matches_by_season.keys())
    teams = sorted(
        {team for season in matches_by_season.values() for team in season.keys()}
    )
    team_match_counts = {team: [] for team in teams}
    for season in seasons:
        season_data = matches_by_season[season]
        for team in teams:
            team_match_counts[team].append(season_data.get(team, 0))

    plot_stacked_bar(
        team_match_counts,
        seasons,
        title="Matches Played by Team by Season (Stacked)",
        xlabel="Season",
        ylabel="Number of Matches",
        legend_title="Teams",
        save="outputs/plot4.png",
    )


if __name__ == "__main__":
    execute()