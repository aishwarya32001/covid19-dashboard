import requests
from tabulate import tabulate
from datetime import datetime

API_URL = "https://disease.sh/v3/covid-19/countries/{}?strict=true"

def get_covid_data(country):
    safe_country = requests.utils.requote_uri(country)
    response = requests.get(API_URL.format(safe_country))
    if response.status_code == 200:
        data = response.json()
        return {
            "Country": data.get("country"),
            "Updated (UTC)": datetime.utcfromtimestamp(data.get("updated", 0) / 1000).strftime("%Y-%m-%d %H:%M:%S"),
            "Population": data.get("population"),
            "Total Cases": data.get("cases"),
            "Today's Cases": data.get("todayCases"),
            "Total Deaths": data.get("deaths"),
            "Today's Deaths": data.get("todayDeaths"),
            "Recovered": data.get("recovered"),
            "Active": data.get("active"),
            "Critical": data.get("critical"),
        }
    else:
        return None

def main():
    country = input("Enter country name (e.g., India, USA): ")
    data = get_covid_data(country)
    if data:
        table = [[k, v] for k, v in data.items()]
        print("\nCOVID-19 Statistics\n")
        print(tabulate(table, headers=["Metric", "Value"], tablefmt="grid"))
    else:
        print("Error: Could not fetch data. Please check the country name.")

if __name__ == "__main__":
    main()
