import matplotlib.pyplot as plt
import csv

# Constants
SEASON        = 'season'
YEAR          = '2016'
BOWLING_TEAM  = 'bowling_team'
EXTRAS        = 'extra_runs'
MATCH_ID      = 'id'
DELIVERIES_ID = 'match_id'

# Global variables
extras_in_dict = {}
match_id_set   = set()


def get_match_ids_for_year():
    """Collect match IDs for the given year."""
    with open('matches.csv', newline='', encoding='utf-8') as csv_file:
        matches = csv.DictReader(csv_file)
        for match in matches:
            if match[SEASON] == YEAR:
                match_id_set.add(match[MATCH_ID])

    match_ids = list(match_id_set)
    match_ids.sort()
    return match_ids


def calculate_extra_runs():
    """Calculate total extra runs conceded per team for the given year."""
    with open('deliveries.csv', newline='', encoding="utf-8") as csv_file:
        deliveries = csv.DictReader(csv_file)
        for delivery in deliveries:
            if delivery[DELIVERIES_ID] in match_id_set:
                team   = delivery[BOWLING_TEAM]
                extras = int(delivery[EXTRAS])

                if team not in extras_in_dict:
                    extras_in_dict[team] = 0

                extras_in_dict[team] += extras

    return extras_in_dict


def plot_extras(extras_dict):
    """Plot bar chart of extra runs conceded per team."""
    teams  = list(extras_dict.keys())
    extras = list(extras_dict.values())

    plt.figure(figsize=(10, 6))
    plt.bar(teams, extras, color='orange')
    plt.xlabel('Team')
    plt.ylabel('Extra Runs')
    plt.title('Extra Runs Conceded per Team in 2016')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def execute():
    """Run the full pipeline: get match IDs, calculate extras, and plot."""
    get_match_ids_for_year()
    extra_runs_conceded = calculate_extra_runs()
    plot_extras(extra_runs_conceded)


if __name__ == "__main__":
    execute()
