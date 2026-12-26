The average US household has shrunk from 3.7 people in 1940 to 2.5 in 2026, and three in ten households are now one person living alone, up from 13% in 1960. People per household every year since 1947 plus 1940, and households by size (one, two or more people) since 1960, from the Census Bureau.

Updated annually (see Upkeep).

## What stands out

- **Smaller every decade.** The average household had 3.67 people in 1940, 3.33 in 1960, 2.63 in 1990 and 2.47 in 2026, the lowest on record.
- **Living alone.** 40.5 million households in 2026 were one person living alone, 30% of the 137 million total, against 6.9 million (13%) in 1960.
- **Big households have become rare.** Households of five or more people were 23% of the total in 1960 and 8.5% in 2026.
- **Fewer children, and fewer adults too.** Since 1940 the average household has lost about 0.6 of a child and 0.6 of an adult: children under 18 fell from 1.14 to 0.53, adults from 2.53 to 1.94. Most of the fall in adults came before 1960; since then it has been mostly fewer children (1.21 in 1960).

## Data

### data/us-household-size.csv

One row per year (1940, then 1947 to 2026): households, the average number of people per household (all ages, under 18 and 18 and over), family households and people per family, and from 1960 the number of households with one, two, three, four, five, six and seven or more people, with the one-person share. Counts are in thousands.

## Caveats

- **Survey estimates.** Figures from 1947 come from the Current Population Survey (March supplement, later the Annual Social and Economic Supplement), with sampling error; 1940 is the decennial census. There is no figure for 1941-1946.
- **Revised years.** Where Census gives a year twice (1993, 2011, 2021), this file keeps the revised estimate, based on the later census population controls (`note` column).
- **Method changes.** The 2025 and 2026 estimates use new population estimates, so part of the change from the year before is method, not real change; 2014 used redesigned income and health-insurance questions.
- **Households, not housing units.** Census weights these figures to people, so household counts differ from the Housing Vacancy Survey's occupied housing units.
- **Rounding.** From 2026 Census rounds estimates to four significant figures, so the sizes may not add exactly to the total.

## Source and licence

Source: US Census Bureau, Historical Households Tables, HH-6 (Average Population per Household and Family: 1940 to Present) and HH-4 (Households by Size: 1960 to Present), https://www.census.gov/data/tables/time-series/demo/families/households.html; files `archive/hh6.xls` and `archive/hh4.xls` as downloaded.

Licence: public domain, a work of the US federal government. Please credit the US Census Bureau.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) checks the two tables each month, rebuilds the CSV when Census publishes a new year (usually November) and commits it after the data gate passes. To run by hand: `sh scripts/fetch.sh && pip install xlrd && python3 scripts/build.py`.
