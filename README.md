US gasoline averaged $3.82 a gallon in November 2026, the highest for any November since 1990, but after inflation November 2012 was about 30% dearer and June 2008 remains the highest month in real terms at $6.23. The average price of a gallon of regular gasoline in the United States each week since August 1990, from the Energy Information Administration's weekly survey of filling stations, with monthly averages and every price restated in November 2026 dollars using the consumer price index.

## What stands out

Gasoline averaged $3.82 a gallon in November 2026, the highest for any November since 1990, after prices jumped from $2.81 in January to $4.48 in May. After inflation it was not a record: November 2012 cost about $5.04 in November 2026 dollars, 30% more, and November 2011 almost as much. The real-terms peak for any month is still June 2008, at about $6.23 in November 2026 dollars.

## Stories from this data

- [Was 2026’s gas price spike the worst ever?](https://datahub.io/blog/gasoline-real-price): US gas prices jumped a record 55% in 13 weeks. After inflation, the peak looks different.

## Data

- `weekly`: the weekly US average retail price of regular gasoline, in dollars at the time and in November 2026 dollars.
- `monthly`: the average of each month's weekly prices, the consumer price index used and the price in November 2026 dollars.

## Coverage and method

Prices are EIA's US average for regular gasoline of all formulations, including taxes, from its Monday survey of retail outlets. Monthly figures here are simple averages of the weekly prices in each month, as EIA's own are; months with fewer than four weekly surveys (August 1990, December 1990 and January 1991, when six weeks are missing from the source, and the current month until it has four) are left out of the monthly table. Prices are converted to November 2026 dollars with the all-items CPI-U (not seasonally adjusted) for the month of each survey; weeks in months whose CPI is unavailable have no real price. The October 2025 CPI was never published because of the government shutdown, so October 2025 has no real price either.

Run `python3 scripts/build.py` to rebuild the CSVs from the files in `archive/`. Add `--download` to fetch the latest figures first; `archive/` holds the files behind the first version.

## Upkeep

Updated weekly, on Wednesdays: a job fetches both series and checks them before publishing. The dollars stay those of November 2026, so past prices do not shift each month. Figures quoted here are as of December 2026.

## Source and licence

[US Energy Information Administration, weekly retail gasoline prices](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=EMM_EPMR_PTE_NUS_DPG&f=W) and [US Bureau of Labor Statistics, consumer price index](https://fred.stlouisfed.org/series/CPIAUCNS), both retrieved through FRED, Federal Reserve Bank of St. Louis. Works of the US federal government, in the public domain. Compiled by DataHub.
