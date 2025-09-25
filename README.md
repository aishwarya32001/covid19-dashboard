# COVID-19 Data Dashboard (Python CLI)

This is a simple command-line tool that fetches **real-time COVID-19 statistics** for any country using the [disease.sh API](https://disease.sh).

## Features
- Enter any country name and get live COVID-19 stats.
- Shows total cases, deaths, recoveries, active cases, and more.
- Neatly displays results in a table.

## Requirements
- Python 3.x
- Libraries: `requests`, `tabulate`

## Installation
1. Install Python 3 from [python.org](https://www.python.org/downloads/).
2. Install the required libraries:

## Usage
Run the script from terminal:

When asked, type a country name (e.g., India, USA).

## Example Output
Enter country name (e.g., India, USA): India
COVID-19 Statistics for India
+----------------+-------------------+
| Metric | Value |
| Country | India |
| Updated (UTC) | 2025-09-22 10:35 |
| Population | 1400000000 |
| Total Cases | 45000000 |
| Today's Cases | 1200 |
| Total Deaths | 530000 |
| Today's Deaths | 25 |
| Recovered | 44400000 |
| Active | 10000 |
| Critical | 500 |
+----------------+-------------------+