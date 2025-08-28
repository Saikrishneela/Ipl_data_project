import matplotlib.pyplot as plt 
import csv 


BATTING_TEAM = 'batting_team'
TOTAL_RUNS = 'total_runs'
team_runs = {}


def calculate_total_runs_by_team():
        with open('deliveries.csv',  newline='' , encoding='utf-8') as csvfile:
                deliveries_reader = csv.DictReader(csvfile)
                for delivery in deliveries_reader:
                        team = delivery[BATTING_TEAM]
                        runs = int(delivery[TOTAL_RUNS])
                        if team not in team_runs:
                             team_runs[team]=0
                        team_runs[team]+=runs
        return team_runs



def matplotlib(score_dict):
        teams = list(score_dict.keys())
        runs = list(score_dict.values())
        plt.figure(figsize=(10, 6))
        plt.bar(teams,runs,color="skyblue")
        plt.xlabel("teams")
        plt.ylabel("runs")
        plt.title("Total Runs by Each Team")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


def main():
        file_path="deliveries.csv"
        Score = calculate_total_runs_by_team()
        matplotlib(Score)

if __name__=="__main__":
        main()

