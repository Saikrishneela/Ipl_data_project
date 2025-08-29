import csv
import matplotlib.pyplot as plt


def get_unique_umpires():
    """Return a set of unique umpire names from matches.csv."""
    unique_umpires = set()

    with open("matches.csv", encoding="utf-8") as csv_file:
        matches = csv.DictReader(csv_file)
        for match in matches:
            unique_umpires.add(match["umpire1"])
            unique_umpires.add(match["umpire2"])

    return unique_umpires


def map_countries_to_umpires():
    """
    Return a dictionary mapping countries to umpires
    (excluding umpires from India).
    """
    umpire_column = "umpire"
    country_column = "country"
    exclude_country = "India"
    countries_to_umpires = {}

    unique_umpires = get_unique_umpires()

    with open("umpires.csv", encoding="utf-8") as csv_file:
        umpire_reader = csv.DictReader(csv_file)
        # normalize column names (strip spaces)
        umpire_reader.fieldnames = [name.strip() for name in umpire_reader.fieldnames]

        for umpire_record in umpire_reader:
            umpire_name = umpire_record[umpire_column].strip()
            umpire_country = umpire_record[country_column].strip()

            if umpire_name in unique_umpires and umpire_country != exclude_country:
                countries_to_umpires.setdefault(umpire_country, []).append(umpire_name)

    return countries_to_umpires


def plot_umpires_by_country(countries_to_umpires):
    """Plot a bar chart of number of umpires grouped by country."""
    number_of_umpires = [len(umpires) for umpires in countries_to_umpires.values()]
    country_names = list(countries_to_umpires.keys())

    plt.figure(figsize=(10, 6))
    plt.bar(country_names, number_of_umpires, color="red")
    plt.xlabel("Countries")
    plt.ylabel("Number of Umpires")
    plt.title("Foreign Umpire Analysis")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def execute():
    """Run the umpire analysis workflow."""
    countries_to_umpires = map_countries_to_umpires()
    plot_umpires_by_country(countries_to_umpires)


if __name__ == "__main__":
    execute()
