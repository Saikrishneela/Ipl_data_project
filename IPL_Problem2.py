import matplotlib.pyplot as plt 
import csv

BATTING_TEAM = 'batting_team'
BATSMAN = 'batsman'
BATSMAN_RUNS = "batsman_runs"

Top_10_runs={}

def Get_Top_10_Batsmen():
    total_runs = {}
    with open('deliveries.csv', encoding="utf-8") as csv_file:
        deliveries_reader = csv.DictReader(csv_file)
        for delivery in deliveries_reader:
            batting_team = delivery[BATTING_TEAM]
            if batting_team == 'Royal Challengers Bangalore':
                batperson = delivery[BATSMAN]
                runs = int(delivery[BATSMAN_RUNS])
                if batperson not in total_runs:
                    total_runs[batperson]=0
                total_runs[batperson]+=runs
        Runs=list(sorted(total_runs.items(),key=lambda x:x[1],reverse=True))
        Top_10_runs = Runs[:10]
        Top_10_runs_dict = dict(Top_10_runs)
    return Top_10_runs_dict


def plotgraph_Top_10(Top_10_runs):
    batperson = list(Top_10_runs.keys())
    runs = list(Top_10_runs.values())
    plt.figure(figsize=(10, 6))
    plt.bar(batperson,runs,color="red")
    plt.xlabel("batperson")
    plt.ylabel("runs")
    plt.title("Top batsman for Royal Challengers Bangalore")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def main():
    Top_10_Batsman_Score_dict=Get_Top_10_Batsmen()
    plotgraph_Top_10(Top_10_Batsman_Score_dict)

if __name__=="__main__":
    main()






#Consider only games played by Royal Challengers Bangalore. 
#Now plot the total runs scored by top 10 batsman playing for Royal Challengers Bangalore over the history of IPL.