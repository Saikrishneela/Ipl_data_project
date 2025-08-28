import matplotlib.pyplot as plt
import csv

def Get_Umpires():
    Umpire_set = set()
    Umpire_1 = 'umpire1'
    Umpire_2 = 'umpire2'
    with open('matches.csv' , encoding = 'utf-8') as csv_file:
        Matches=csv.DictReader(csv_file)
        for match in Matches:
            Umpire_set.add(match[Umpire_1])
            Umpire_set.add(match[Umpire_2])
        return Umpire_set

def Countrys_of_Umpire():
    Umpire='umpire'
    Country=' country'
    India = ' India'
    CountryByUmpires = {}
    Umpires_Set = Get_Umpires()
    with open('umpires.csv' , encoding = 'utf-8') as csv_file:
        UmpiresReader = csv.DictReader(csv_file)
        for EachUmpiresRow in UmpiresReader:
            if EachUmpiresRow[Umpire] in Umpires_Set and EachUmpiresRow[Country] != India:
                CountryByUmpires.setdefault(EachUmpiresRow[Country], []).append(EachUmpiresRow[Umpire])
    return CountryByUmpires

def plotGraph_Umpire_Countries(CountryByUmpires):
    Number_of_Umpires = [len(value) for value in CountryByUmpires.values()]
    Countries = CountryByUmpires.keys()
    plt.figure(figsize=(10, 6))
    plt.bar(Countries,Number_of_Umpires,color="red")                            
    plt.xlabel("Countries")
    plt.ylabel("Number_of_Empires")
    plt.title("Foreign umpire analysis")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():
    Countries_of_Umpires_By_Dict = Countrys_of_Umpire()
    plotGraph_Umpire_Countries(Countries_of_Umpires_By_Dict)

if __name__=="__main__":
    main()