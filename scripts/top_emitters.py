"""Build data/top-emitters.csv (the chart resource) from the main table.

Selected major emitters, 1950-2020, in megatonnes of carbon (main-table Total
in thousand metric tons of carbon divided by 1,000). Only years with an
observation in the main table are written: no zero-filling, so a series simply
stops or starts where the source does.

Germany is one series: FEDERAL REPUBLIC OF GERMANY (West Germany) to 1990, then
GERMANY from 1991. The USSR (to 1991) and Russia (from 1992) stay separate.

Run from the repository root: python scripts/top_emitters.py
"""
import csv

MAIN = 'data/fossil-fuel-co2-emissions-by-nation.csv'
OUT = 'data/top-emitters.csv'
START, END = 1950, 2020

# (chart label, main-table Country, first year, last year)
SERIES = [
    ('United States', 'UNITED STATES OF AMERICA', START, END),
    ('China', 'CHINA (MAINLAND)', START, END),
    ('USSR', 'USSR', START, END),
    ('Japan', 'JAPAN', START, END),
    ('India', 'INDIA', START, END),
    ('Russia', 'RUSSIAN FEDERATION', START, END),
    ('United Kingdom', 'UNITED KINGDOM', START, END),
    ('Canada', 'CANADA', START, END),
    ('Germany (West Germany to 1990)', 'FEDERAL REPUBLIC OF GERMANY', START, 1990),
    ('Germany (West Germany to 1990)', 'GERMANY', 1991, END),
    ('France', 'FRANCE (INCLUDING MONACO)', START, END),
]


def main():
    totals = {}
    with open(MAIN, newline='') as f:
        for row in csv.DictReader(f):
            if row['Total'] != '':
                totals[(row['Country'], int(row['Year']))] = int(row['Total'])

    with open(OUT, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(['country', 'year', 'total_mt'])
        for label, source, first, last in SERIES:
            for year in range(first, last + 1):
                if (source, year) in totals:
                    w.writerow([label, year, round(totals[(source, year)] / 1000, 2)])


if __name__ == '__main__':
    main()
