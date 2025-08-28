import matplotlib.pyplot as plt                                                                 #Extra runs conceded per team in the year 2016#
import csv

Season='season'
year='2016'
Bowling_team = 'bowling_team'
Extras = 'extra_runs'
Extras_in_dict={}
ID = 'id'
delivires_ID = 'match_id'
match_id_set = set()

def Year_2016():
    with open('matches.csv',newline='',encoding='utf-8') as csv_file:
        paticular_year = csv.DictReader(csv_file)
        for matchid in paticular_year:
            if matchid[Season]==year:
                match_id_set.add(matchid[ID])
        list_id=list(match_id_set)
        list_id.sort()


def Extra_runs():
    with open('deliveries.csv', newline='', encoding="utf-8") as csv_file:
        extra_runs=csv.DictReader(csv_file)
        for runs in extra_runs:
            if runs[delivires_ID] in match_id_set:  
                teams = runs[Bowling_team]
                extras = int(runs[Extras])
                if teams not in Extras_in_dict:
                    Extras_in_dict[teams]=0
                Extras_in_dict[teams]+=extras
    return Extras_in_dict


def plot_extras(Extras_in_dict):
    team = list(Extras_in_dict.keys())
    extra = list(Extras_in_dict.values())
    plt.figure(figsize=(10, 6))
    plt.bar(team, extra, color='orange')
    plt.xlabel('team')
    plt.ylabel('extra')
    plt.title('Extra Runs Conceded per Team in 2016')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():
    Year_2016()
    Extra_run_conceed=Extra_runs()
    plot_extras(Extra_run_conceed)

if __name__=="__main__":
    main()