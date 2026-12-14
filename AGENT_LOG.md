# Agent log

Add a dated entry each time you work with your AI coding agent, with the newest entry at the bottom. Each entry records what you asked the agent, what it produced, and what you checked or changed. Paste your key prompts in exactly as you typed them. Include at least one time the agent got something wrong, and how you caught it.

Copy this outline for each entry:

```markdown
## YYYY-MM-DD: What you worked on

- **Asked:** "Paste your prompt here."
- **Agent produced:** What it made or changed.
- **Checked or changed:** How you checked it, and what you fixed.
```

## 2026-11-19: City median sale price chart and table

- **Asked:** "Read AGENTS.md and docs/data_description_sheet.md first. Then add a horizontal bar chart of the median shale price for each city above the table on index.html. Keep the table and the $10,000 rule as they are." Then: "There's no table yet. Please add both: a table of each city's sales count and median sale price, and the horizontal bar chart of median sale price above it. [...] Yes, the $10,000 rule means leave out sales under $10,000 (and blank prices). State the rule on the page, with how many sales it removed. Keep it on the branch and open a pull request into main."
- **Agent produced:** `scripts/city_median_prices.py`, which writes `data/city_median_sale_prices.json` (sales count and median per city, plus the rule and the counts removed). `index.html` now shows the rule, a horizontal bar chart, and a table, all drawn from that JSON. Result: 35,442 rows; 40 left out under $10,000; none blank; 35,402 used in 18 cities.
- **Checked or changed:** The agent rendered the page in a headless browser at 375 px and 1200 px wide. It found no sideways scrolling and no script errors, and it found 18 bars and 18 table rows. It also fixed two problems it saw in a phone screenshot: value labels overlapping short bars, and a half-dollar median showing one decimal place. Not yet checked by you.

## 2026-12-14: Q1 to Q6 report page and independent check

- **Asked:**
  > Read AGENTS.md, README.md and docs/data_description_sheet.md first.
  >
  > This is the final project. Rebuild index.html as a report-style site that will eventually answer Q1–Q10. This round, do Q1–Q6 only, each in its own section labeled Q1–Q6, with a written answer stating the exact numbers and a chart with the key values labeled. Replace the old Part 1 chart and table.
  >
  > Rules (replace the old "$10,000 rule" everywhere):
  > - Valid price = sale_price from $10,000 to $5,000,000 inclusive. Use it everywhere except Q2 and the first ranking in Q3, which use all rows.
  > - City = city + ", " + state (18 values). Campus area = the university column (11 values).
  > - Days on market = contract_date minus list_date, only rows with both dates. Blank is not zero.
  > - Year and month come from sale_date. Use the median unless the question says mean.
  > - Never drop rows for duplicate addresses; listing_id is the key.
  > - When cities or campus areas tie, report all of them in the text and highlight all of them in the chart.
  >
  > Questions:
  > - Q1: Which city has the highest median sale price? Show every city.
  > - Q2: All rows. Which city's mean sale price is furthest above its median, as (mean − median) / median? Show the mean and median of every city, and explain in 1–2 sentences what causes the largest gap.
  > - Q3: Rank cities by mean sale price using all rows, then using valid prices only (rank 1 = highest). Which cities change rank, and by how many positions?
  > - Q4: For each campus area, the percent change in median sale price from 2024 to 2025. Which had the largest increase, and which decreased?
  > - Q5: Median days on market by campus area. Which is slowest and which is fastest?
  > - Q6: For each campus area, sum of tax_annual_amount divided by sum of sale_price, using rows with a valid price and tax_annual_amount > 0 and < 10% of the sale price. Highest and lowest?
  >
  > Layout: one long report-style page. Each question gets a written answer beside its chart. Highlight the answer in one accent color and keep everything else gray. Use different chart types where they fit, for example a bar chart for Q1, a dumbbell chart for Q2, a slope chart for Q3, and a box plot for Q5. Format numbers like $410,000 and 7.6%. Show a loading message while the data loads.
  >
  > Compute the answers in the page's script from data/college_town_home_sales.csv, because later rounds add filters. Also add scripts/check_answers.py, using only the Python standard library, that computes Q1–Q6 independently and prints them. Run it, confirm it matches the page, and put both sets of numbers in the pull request description.
  >
  > Use Apache ECharts, loaded with a script tag, for every chart. It has tooltips, box plots and a dark theme we will need later.
  >
  > Add an entry to AGENT_LOG.md, then open a pull request into main. Don't merge it.
- **Agent produced:** A rebuilt `index.html`: one report page with a section for each of Q1 to Q6, a written answer beside each chart, and a table of every city's mean and median under Q2's chart. The page's script reads `data/college_town_home_sales.csv` in the browser and computes every number. It shows a loading message while the file loads. Every chart is Apache ECharts 5.5.1, which is vendored in `vendor/echarts/` with its license because the CDN was not reachable from the build environment. Q1 is a bar chart, Q2 a dumbbell chart, Q3 a slope chart, Q4 and Q6 bar charts, and Q5 a box plot. The answer and the chart share one accent color, and everything else is gray. Also added `scripts/check_answers.py`, which uses only the standard library and computes Q1 to Q6 separately. Removed the old Part 1 files, `scripts/city_median_prices.py` and `data/city_median_sale_prices.json`, because only the replaced chart used them.
- **Checked or changed:** The agent loaded the page in a headless browser with no script errors. It compared all 87 chart values against the output of `scripts/check_answers.py`, and all 87 match. It checked the desktop layout and a 375 px phone layout, and it found no sideways scrolling. The agent got several things wrong in its first draft, and it caught them in screenshots before publishing. The slope chart lost its second column heading. The Q5 median values were not drawn, and the ones that were drawn sat between rows. The Q4 label for the negative bar ran into a campus name. The Q1 text highlighted Urbana, IL, but the chart highlighted only Davis, CA. It also fixed these: the phone layout of the Q2 chart, where the value labels overlapped city names, now hides them, and the table below the chart keeps every value. Not yet checked by you.

## 2026-12-14: Round 2: filters, key numbers, and Q7 to Q10

- **Asked:**
  > PR #2 is merged. Start a new branch from the latest main.
  >
  > Round 2: add filters, key numbers, and Q7–Q10. Keep Q1–Q6 exactly as they are; the filters must never change them.
  >
  > 1. Filters panel with key numbers (put it after Q6, in an "Explore" section):
  > - Filters: campus area, city, year of sale, bedrooms (exact), minimum price and maximum price (number inputs).
  > - Key numbers that update automatically when a filter changes: number of sales, median sale price, median days on market, median price per square foot (skip rows where living_area_sqft is 0 or blank).
  > - The valid-price rule always applies, so a price above $5,000,000 or below $10,000 is never counted, even if the visitor types a wider range. Ranges include their end values.
  > - Add a "Reset filters" button, and show a friendly message when the filters match no sales.
  >
  > 2. Q7–Q10, each in its own section with its own controls, a written answer and a chart. Both must update when a control changes, computed from the data, not fixed numbers:
  > - Q7: choose a number of bedrooms (exactly that number). Which city has the lowest median sale price? Show every city's median and number of sales. Valid prices only.
  > - Q8: type a minimum and maximum price (any amount). Which city has the shortest median days on market? Show every city's median days and number of sales used. Valid prices, both dates.
  > - Q9: choose a city and a year. How many sales were recorded in each month, January to December, including months with zero? Which month had the most? Use all rows with a sale date (no price rule).
  > - Q10: choose a campus area, type a maximum budget, and choose a minimum number of bedrooms (that number or more). What is the median miles_to_campus, and how many sales meet the conditions? Valid prices only. Use a histogram.
  > - Report every tied city or month in the text and highlight all of them in the chart. Highlight answers in the accent color, as in Q1–Q6.
  >
  > 3. Extend scripts/check_answers.py so it also computes Q7–Q10 for these settings: Q7 at 1 and 3 bedrooms; Q8 at $250,000–$499,999 and $400,000–$400,000; Q9 for Champaign, IL 2025 and Madison, WI 2023; Q10 for University of Illinois Urbana-Champaign with a $400,000 budget and 3+ bedrooms. Set the page to each of those settings in the headless browser and confirm it shows the same answers.
  >
  > Add an AGENT_LOG.md entry, then open a pull request into main with both sets of numbers in the description. Don't merge it.
- **Agent produced:** A new **Explore** section after Q6, with campus area, city, year of sale, bedrooms (exact), minimum and maximum price, and a Reset button. Four key numbers update as the filters change: sales, median sale price, median days on market, and median price per square foot (rows with blank or zero living area are skipped). The valid-price rule always applies, so typed prices are clipped to $10,000 to $5,000,000, with a note when that happens. Q7 (lowest median by bedroom count), Q8 (shortest median days by price range), Q9 (sales by month for a city and year, zeros included) and Q10 (median miles to campus and a histogram, by campus area, budget and minimum bedrooms) each have their own controls. Every tied city or month is named in the text and highlighted. `scripts/check_answers.py` now also computes Q7 to Q10 at the tested settings, and `--json` prints those results. Q1 to Q6 are unchanged: the page's answers, the Q2 table and all six chart data sets match `main` exactly.
- **Checked or changed:** The agent loaded the page in a headless browser with no script errors. It set every tested control to the settings in the request and compared the drawn chart data with the checker's JSON: all 80 values match. It compared the Explore numbers for one combined filter with an independent calculation: they match. It also checked the desktop and 375 px layouts. The agent got three things wrong in the first draft and caught them when it checked: the campus dropdown and the navigation links ran past the right edge of a phone screen, and Q7's text said "1 bedrooms". The agent fixed all three. Not yet checked by you.
