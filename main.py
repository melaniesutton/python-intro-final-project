import requests
import os

# API url and key                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                "
API_URL = f"https://api.restcountries.com/countries/v5?limit=10"  
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

headers = {
    "Authorization": f"Bearer {API_KEY}",  
    "Content-Type": "application/json"
}

def fetch_data():
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    try:
        response = requests.get(API_URL, headers=headers)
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
            "capital": caps[0]["name"] if caps else "N/A",
        })
    return records

def display_results(results):
    """Print results to the terminal in a readable format."""
    for country in results:
        print("================")
        print(f"Country Name:   {country['name']}")
        print(f"Capital:        {country['capital']}")
    print("================")


def main():
    data = fetch_data()
    if not data:
        return

    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()
