# College-town home sales

What homes sell for near America's college campuses.

**Live site: https://krithik1-ux.github.io/campus-home-sale/**

## What the site answers

The site answers ten questions about home sales near 11 college campuses in 18 cities. Questions 1 to 6 are fixed answers, each with a chart, computed from the whole dataset. Questions 7 to 10 are interactive: their controls change the answer and chart. An Insights section explains how the valid-price rule changes the results and describes how the site was built with a coding agent.

## Features

- **Key numbers and filters.** The Explore section filters the sales by campus, city, year of sale, bedrooms and price, and shows the count and key medians.
- **Map filter.** Click a campus marker on the map to filter by that campus.
- **Range sliders.** Set distance from campus and year built with two-handle sliders, or type the values.
- **Home feature filter.** Filter by garage, basement and fireplace. A blank value is shown as Unknown, never No.
- **Shareable links.** Every filter is kept in the page address, so a copied link opens the same view.
- **Side-by-side comparison.** Pick any two campus areas or cities and compare their medians.
- **Sortable table.** Sort the results by place by any column, in either direction.
- **Light and dark mode.** The toggle follows your system setting by default and remembers your choice for the visit.
- **Phone layout.** The page works at phone widths, with no sideways scrolling.
- **Data and methods.** The rules, missing-value handling and citation are on the page.

## Data rules

- **Valid price:** a sale price from $10,000 to $5,000,000, inclusive. Sales outside that range are left out of every answer except Q2 and the first ranking in Q3, which use all rows.
- **Days on market:** contract_date minus list_date, for valid-price sales that have both dates. A blank date is never counted as zero.
- **Medians:** the answers use medians unless a question says mean. Q2 and Q3 use means.

The Data and methods section on the site lists the rest, including blank dates, blank year built, Unknown home features and living area of 0.

## How it was built

The site was built with Claude Code on the web, over several rounds of pull requests: setup, Q1 to Q6, Q7 to Q10 and the filters, the map and sharing, the comparison, results table and dark mode, the Insights section, three design rounds, and this README. Each round was checked before it was merged.

- `scripts/check_answers.py` computes the answers separately, without the page's code, so the page's numbers can be compared with an independent calculation.
- `AGENT_LOG.md` is the log of the prompts given to the agent in each round, with what it produced and what was checked.
- `AGENTS.md` holds the project instructions for the agent.

## Repository layout

- `index.html`: the whole site, with its styles and script.
- `data/`: the dataset, `college_town_home_sales.csv`, and the same data in Excel, SQLite, DuckDB and Parquet formats. The site reads the CSV file. The other formats are for checking numbers a second way.
- `docs/`: `data_description_sheet.md`, which describes every column and the problems in the data.
- `scripts/`: `check_answers.py`, the independent check.
- `vendor/`: ECharts, Leaflet and the fonts, with their license files.
- `AGENTS.md` and `AGENT_LOG.md`: the agent's instructions and log.
- `.github/workflows/pages.yml`: publishes the repository to GitHub Pages on each push to `main`.

## Citation

College-town home sales dataset, version 1.0 (2026). University of Illinois-Deloitte Foundation Center for Business Emerging Technologies. Data collected March 2026.

## Credits and licenses

- **Apache ECharts 5.5.1** draws the charts. Apache License 2.0; see `vendor/echarts/LICENSE`.
- **Leaflet 1.9.4** draws the map. BSD 2-Clause License; see `vendor/leaflet/LICENSE`.
- **OpenStreetMap** supplies the map tiles. Map data © OpenStreetMap contributors, available under the Open Database License. See https://www.openstreetmap.org/copyright.
- **Inter** and **Space Grotesk** are the fonts. SIL Open Font License 1.1; see `vendor/fonts/LICENSE-Inter.txt` and `vendor/fonts/LICENSE-Space-Grotesk.txt`.
