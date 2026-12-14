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
