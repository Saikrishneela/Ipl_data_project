import matplotlib.pyplot as plt
import csv

year='season'
Matches_Played={}

def Matches_Played_Per_Year():
    
    with open('matches.csv', newline='', encoding='utf-8') as csv_file:
        Matches=csv.DictReader(csv_file)
        for match in Matches:
            Every_year=match[year]
            if Every_year not in Matches_Played:
                Matches_Played[Every_year]=0
            Matches_Played[Every_year]+=1
    return Matches_Played

def plot_Every_year_graph(Matches_Played):
    Matches_year=list(Matches_Played.keys())
    Matches_played=list(Matches_Played.values())
    plt.figure(figsize=(10, 6))
    plt.bar(Matches_year,Matches_played,color="red")                            
    plt.xlabel("Matches_year")
    plt.ylabel("Matches_played")
    plt.title("Number of matches played per year for all the years in IPL.")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
        
        
        
def execute():
    Ipl_Season = Matches_Played_Per_Year()
    plot_Every_year_graph(Ipl_Season)

if __name__ == "__main__":
    execute()
        
                                                                                        
