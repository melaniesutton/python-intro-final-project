import requests
import os
import matplotlib.pyplot as plt

# API url and key                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                "
API_URL = f"https://api.restcountries.com/countries/v5"
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

headers = {
    "Authorization": f"Bearer {API_KEY}",  
    "Content-Type": "application/json"
}

def fetch_data(region, limit):
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    params = {"region": region,"limit": limit}
    try:
        response = requests.get(API_URL, headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    records = []

    countries = data["data"]["objects"]

    for country in countries:
        caps = country.get("capitals", [])
        records.append({
            "name": country["names"]["common"],
            "region": country["region"],
            "population": country["population"],
            "capital": caps[0]["name"] if caps else "N/A",
        })
    return records

def display_results(results):
    """Print results to the terminal in a readable format."""
    for country in results:
        print("================")
        print(f"Country Name:   {country['name']}")
        print(f"Capital:        {country['capital']}")
        print(f"Region:        {country['region']}")
        print(f"Population:        {country['population']}")
    print("================")

    # """Print results to the terminal in a readable format."""
    # labels = [r["name"] for r in results]
    # values = [r["population"] / 1_000_000 for r in results]

    # plt.bar(labels, values)
    # plt.xticks(rotation=45, ha="right")
    # plt.xlabel("Country")
    # plt.ylabel("Population (in millions)")
    # plt.title("Population of Countries")
    # plt.tight_layout()
    # plt.savefig("sample_chart.png")
    # plt.show()

def main():
    
    region = input("Enter a region: ")
    try:
        country_limit = int(input("Enter a limit: "))
    except ValueError as e:
        print("Invalid entry, please enter a number.")
    data = fetch_data(region, country_limit)
    if not data:
        return

    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()
