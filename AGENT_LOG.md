# Agent log

A dated entry for each round, newest at the bottom. Each entry records what was asked, what the agent produced, and what was checked.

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

## 2026-12-14: Round 3: map, range filters, feature filters, and shareable links

- **Asked:**
  > PR #3 is merged. Start a new branch from the latest main.
  >
  > Round 3: add four required features to the Explore section. Keep Q1–Q6 exactly as they are.
  >
  > 1. Map filter: an interactive map (use Leaflet with OpenStreetMap or CARTO tiles, loaded the same way as ECharts) that shows the 11 campus areas. Place each campus at its landmark listed in docs/data_description_sheet.md, or at the median latitude and longitude of its sales if you can't confirm a landmark. Size each marker by the number of matching sales. Clicking a marker sets the campus-area filter, so the key numbers update; clicking it again, or Reset filters, clears it. Show the selected campus clearly.
  >
  > 2. Range filter with a slider and number inputs: add filters for distance from campus (miles_to_campus) and year built. Each needs a draggable two-handle range slider AND number inputs for the minimum and maximum, kept in sync both ways. Ranges include their end values. Rows with a blank year_built are left out only when the year-built range is narrowed.
  >
  > 3. Home feature filter: garage (has_garage), basement (has_basement) and fireplace (has_fireplace), each with Any, Yes, No and Unknown. A blank value is Unknown, never No.
  >
  > 4. Shareable filters: save every Explore filter, and the Q7–Q10 controls, in the page address (query string), for example ?city=iowa-city-ia&beds=3. Opening a copied link must restore the same view. Add a "Copy link to this view" button. Reset filters clears the address too.
  >
  > All Explore filters, including the map, must update the key numbers. Add a line such as "1,909 of 35,371 sales match" that updates too.
  >
  > Test each feature in the headless browser: check the key numbers for a few filter combinations against an independent Python calculation, check that the slider and the number inputs stay in sync, and check that opening a saved link restores the view. Also fix "1 sales used" in Q8.
  >
  > Add an AGENT_LOG.md entry, then open a pull request into main with the test results in the description. Don't merge it.
- **Agent produced:** In the Explore section, an interactive Leaflet map of the 11 campus areas (Leaflet 1.9.4 in `vendor/leaflet/`, BSD 2-Clause, loaded with a script tag like ECharts; tiles from CARTO, which is OpenStreetMap-based). Each marker is sized by the sales matching the other filters, on one fixed scale. A click, or Enter on a focused marker, sets the campus filter; a second click clears it. The selected marker turns accent-colored and the page names it. Two-handle sliders with number boxes for distance from campus and year built, kept in sync both ways. Garage, basement and fireplace filters with Any, Yes, No and Unknown. Every Explore filter and every Q7 to Q10 control is saved in the address bar, and "Copy link to this view" copies it. Reset filters clears the Explore filters from the address. A line above the tiles reads "N of 35,371 sales match." Also fixed "1 sales used" in Q8, and the same singular/plural bug in the Q7, Q9 and Q10 text and tooltips.
- **Checked or changed:** `scripts/check_answers.py` computes nine Explore cases independently, both the key numbers and the map counts, and it still prints Q1 to Q6 and Q7 to Q10 unchanged. The browser test opened each case as a saved link and compared the page with the checker: all key numbers and all 11 map counts match in all nine cases. It drove the controls too: the slider and number box stayed in sync in both directions, a handle could not pass the other, a typed value outside the data was held to the end of the data, clicking and pressing Enter on a map marker set and cleared the campus filter, Reset cleared the address, Copy put the address on the clipboard, and a link restored every control. The Q7 to Q10 settings in a link also match the checker. Q1 to Q6 match `main` in all 21 fields compared (answers, titles, chart labels, the Q2 table and the method notes). There were no page errors. The map tiles could not load in the test environment, because its network does not allow the tile servers, so the map was checked with a plain background. Campus positions use the median location of each campus's sales, because the data sheet does not give the landmark coordinates. The agent did not confirm them from a source. The browser test was run in a scratch directory, not committed. Not yet checked by you.

## 2026-12-14: Round 4: map tiles, compare two places, results table, dark mode, data and methods

- **Asked:**
  > PR #4 is merged. Start a new branch from the latest main.
  >
  > Round 4: fix the map, then add the last five required features. Keep Q1–Q6 exactly as they are.
  >
  > 0. Fix the map first: on the live site the CARTO tiles show an "API KEY REQUIRED" watermark instead of a map. Switch to a tile source that needs no API key and no account, such as the standard OpenStreetMap tiles (tile.openstreetmap.org) with the correct attribution. Don't add any API key. Since you can't load tiles from your environment, tell me exactly what I should see on the live site so I can confirm it.
  >
  > 1. Side-by-side comparison: in Explore, let a visitor pick any two campus areas or cities and show, side by side, at least their number of sales, median sale price, median days on market, median price per square foot and median miles to campus. It should use the other Explore filters (not campus or city). Save the two choices in the page address like the other filters.
  >
  > 2. Sortable table: a "Results by place" table with a toggle between Cities and Campus areas. Columns: name, number of sales, median sale price, median price per sq ft, median days on market, median miles to campus. It follows the Explore filters. Clicking a column header sorts it; clicking again reverses. Use proper SVG icons (not text arrows like ▲▼) that show which column is sorted and in which direction, and set aria-sort on the header.
  >
  > 3. Light and dark modes: a toggle button in the page header. Every chart, the map, the table, the controls and the tooltips must stay readable in both. For the map in dark mode, keep the same tiles and darken them with a CSS filter on the tile layer rather than using a second tile provider. Remember the choice for the visit, and start in the visitor's system setting.
  >
  > 4. Responsive layout: check the whole page at 1280px, 768px (tablet) and 375px (phone). On a phone, nothing may need sideways scrolling, including the table (stack or wrap it rather than scroll if you can) and the charts' labels.
  >
  > 5. Data and methods section near the end of the page: state the price rule, how days on market is computed, how missing values are handled (blank dates, blank year built, Unknown home features, living area of 0), that Q1–Q6 ignore the filters, and cite the dataset exactly as in docs/data_description_sheet.md. Include a short list of which chart type each of Q1–Q10 uses.
  >
  > Test each feature in the headless browser: check the comparison and table numbers for a few filter settings against an independent Python calculation, test sorting in both directions, and take screenshots of light and dark mode at all three widths.
  >
  > Add an AGENT_LOG.md entry, then open a pull request into main with the test results in the description. Don't merge it.
- **Agent produced:** The map now uses standard OpenStreetMap tiles from tile.openstreetmap.org, with no API key. The comparison section lets a visitor pick any two cities or campus areas and shows sales, median sale price, median days on market, median price per square foot and median miles to campus side by side, using the other Explore filters. Its two choices are saved in the address. A "Results by place" table switches between cities and campus areas, follows every Explore filter, and sorts by any column in either direction, with inline SVG arrows and aria-sort on each heading. A light and dark mode toggle in the header starts from the system setting and is remembered for the visit; dark mode darkens the same map tiles with a CSS filter and redraws the charts in a dark palette. On phones the results table stacks into cards, so nothing scrolls sideways. A new "Data and methods" section near the end covers the price rule, days on market, missing values, which filters apply, and the chart type for each question. Q1 to Q6 are unchanged.
- **Checked or changed:** `scripts/check_answers.py` computes the comparison and results table for four filter and place settings, separately from the page. The browser test checked all 53 items: every comparison value and every table cell in both views for all four settings, sorting in both directions for each column with aria-sort and the icon state, the comparison choices surviving a saved link, OpenStreetMap tiles and attribution, the system-start and remembered theme, and no sideways scrolling at 1280, 768 and 375 px in both themes. Q1 to Q6 match `main` in all 21 fields compared. The browser test found one bug, which was fixed: changing a comparison place did not update the address. Not yet checked by you. For the map, on the live site you should see light street map tiles (streets, parks, water in blue, labels in English) with an "© OpenStreetMap contributors" credit at the bottom right and no "API KEY REQUIRED" text. The 11 gray campus markers sit over the United States. Clicking one turns it orange and filters the page.

## 2026-12-14: Round 5: Insights section, price rule and working with a coding agent

- **Asked:**
  > PR #5 is merged. Start a new branch from the latest main.
  >
  > Round 5: add an "Insights" section after Q10 and before "Data and methods", with two parts of 150 to 300 words each. Every number must be computed from the data and match what the site shows. Add it to the navigation.
  >
  > P1, Data quality: use problem 3 from "Five things that will bite you" in docs/data_description_sheet.md. Explain the rule (valid price $10,000 to $5,000,000 inclusive; 71 sales left out: 40 under $10,000 and 31 over $5,000,000). Show how it changed results: overall mean and median before and after; the cities whose mean moved most; Athens, GA's mean falling from $491,377 to $455,639 and its rank moving from #9 to #11; and how little the medians moved compared with the means. Include a small table or chart styled like the rest of the site, readable in dark mode and on a phone.
  >
  > P2, Working with a coding agent: first person, from the user's notes. Keep the user's opinions as written; add no claims they did not make.
  >
  > Report the word count of each part. Add an AGENT_LOG.md entry. Open a PR into main with both texts in the description. Do not merge.
- **Agent produced:** A new Insights section between Q10 and "Data and methods", linked from the navigation. Part 1 (about 196 words of prose) states the price rule and its 71 left-out sales (40 under $10,000, 31 over $5,000,000), gives the overall mean ($509,380 before, $500,972 after) and median ($410,000 both ways), and shows Athens, GA's mean ($491,377 to $455,639, rank #9 to #11). A table gives the five cities whose mean moves most, with sales, means, medians and ranks before and after. Medians move at most $3,750 in those cities, while means move up to $36,106. Part 2 (265 words) is written in the user's first person from their notes, with their opinions kept as given. Every figure in Part 1 is computed in the page from the rows. `scripts/check_answers.py` computes the same figures separately and prints them, with a `--json` key.
- **Checked or changed:** The browser test ran 45 checks: the table cells for all five cities against the checker's JSON, the Athens and overall figures in the text, the section order and nav link, the Q1 to Q10 answers matching `main`, no sideways scrolling at 1280 and 375 px, and no page errors. Tile requests to tile.openstreetmap.org fail in the test sandbox (blocked by its proxy), so they were excluded from the error check. Screenshots were taken in light and dark mode at 1280 and 375 px. A caption rendered one letter per line on phones and was moved above the table. Not yet checked by you. On the live site you should see the Insights heading between Q10 and "Data and methods", a table of five cities, and figures matching the table.

## 2026-12-14: Design round 1: typography, color and layout

- **Asked:**
  > PR #6 is merged. Start a new branch from the latest main.
  >
  > Design round 1 of 3: typography, color palette, and layout, as its own pull request. Don't change any numbers or answer text.
  >
  > 1. Typography: free Google Fonts (Space Grotesk for headings, Inter for body and captions), self-hosted from @fontsource if the CDN is blocked. Clear differences in size and weight; tabular numbers for figures and tables.
  > 2. Color palette: CSS variables for accent, a quieter color, background, surface, text and border, each for light and dark mode. Use them in every chart, map marker, table, tile and control. Text passes WCAG AA in both modes.
  > 3. Layout: one spacing scale and a max width. A proper header (title, one-line description, nav, dark-mode toggle), a short intro with 3 to 4 headline numbers, sections clearly separated, a question-number label above each question heading, consistent answer and chart columns, and an even Explore filter grid.
  >
  > Check at 1280, 768 and 375 px in light and dark mode, with no sideways scrolling. Confirm Q1 to Q10 answer text is unchanged from main. Add an AGENT_LOG.md entry, then open a pull request titled "Design round 1: typography, color and layout" with before-and-after notes. Don't merge.
- **Agent produced:** Space Grotesk (headings) and Inter (body) are self-hosted in `vendor/fonts/` (woff2 files from the @fontsource packages, with their SIL Open Font License texts). Headings, body and captions are set at distinct sizes and weights; tables and figures use tabular numerals. One set of CSS variables defines the palette in each mode, and the chart code reads those same variables, so charts, map markers, tables, tiles and controls share it. Text and accent colors pass WCAG AA on the page background in both modes. The page has a title row with the dark-mode toggle, a one-line tagline, the existing intro, four headline numbers (sales in the file, cities, campus areas, median sale price, each computed from the rows), and the navigation. Each question heading has a "Question N" label above it; the heading keeps the question text. The Explore filters use a four-column grid on desktop, two on tablet and one on phone, and the range fields span two columns. Spacing uses one scale and a 72 rem maximum width.
- **Checked or changed:** A headless browser test ran 30 checks: the answers for Q1 to Q10, the Explore count, tiles and results table, the Insights section and the method text match `main` exactly; both fonts load; no sideways scrolling at 1280, 768 and 375 px in light and dark mode; no page errors apart from blocked map-tile requests in the test sandbox. The checker still runs. Not yet checked by you. On the live site, look at the title row, the four headline numbers, the "Question N" labels, and the Explore filter grid on desktop, tablet and phone, in both modes. The map note still says "CARTO" (stale text from an earlier round, left unchanged because this round does not change text); it is a candidate for the next round.

## 2026-12-14: Design round 2: charts, map and controls

- **Asked:**
  > PR #7 is merged. Start a new branch from the latest main.
  >
  > Design round 2 of 3: charts, map and controls, as its own pull request. Don't change any numbers or answer text.
  >
  > 1. Chart finish: a title and axis titles on every chart; formatted axis numbers; round axis starts; no overlapping or cut-off labels (Q4's label and long campus names); Q5's box plot limited to about 200 days with the count beyond it noted, medians unchanged; tooltips styled with the site's fonts and palette.
  > 2. Map: a short name label on each marker, readable in both modes; fit to the markers; the note credits OpenStreetMap only.
  > 3. Controls: styled selects, inputs, buttons, sliders and toggle in both modes; hover states and focus rings; Explore filters grouped as Location, Sale, Home and Ranges on an even grid; SVG sort icons clear in both modes.
  >
  > Check at 1280, 768 and 375 px in light and dark mode, with no sideways scrolling. Confirm Q1 to Q10 and Explore results are unchanged from main. Add an AGENT_LOG.md entry, then open a pull request titled "Design round 2: charts, map and controls". Don't merge.
- **Agent produced:** Every chart in Q1 to Q10 now has axis titles (for example "Month of sale" and "Number of sales" on Q9, "Miles to campus" and "Number of sales" on Q10). Money axes use short labels such as "$400k" and "$1.2M", percent axes use "7.6%" style, and day axes read "20 days". Axis bounds are rounded to round steps. Q4's left margin now leaves room for the "−4.6%" label, and campus names have more space. Q5's axis stops at 200 days, and a note under the chart says how many valid-price sales took longer (606) and that every median, box and whisker still uses all sales. The map labels each marker with a short campus name (for example "Illinois", "UC Davis", "Penn State"), with label sides chosen to keep the Midwest labels apart. The map note credits OpenStreetMap only. The Explore filters are grouped as Location (campus, city), Sale (year, bedrooms, minimum and maximum price), Home (garage, basement, fireplace) and Ranges (distance and year-built sliders). Selects and inputs have a custom border, chevron and height; buttons and the toggle have hover states; focus rings are 3 px accent with a 2 px offset. Sorted table headers are accent-colored, with the SVG arrow showing the direction.
- **Checked or changed:** A headless browser test ran 30 checks: Q1 to Q10 answers, the Explore count, tiles and results table, Insights and method text match `main` exactly, both fonts load, and no sideways scrolling at 1280, 768 and 375 px in light and dark mode. The checker still runs. Q3's slope chart has no numeric rank axis; its column headers and chart title name the measure. Not yet checked by you. On the live site, look at the axis titles and round axis values on each chart, the Q5 note, the map labels at desktop and phone widths, and the four filter groups on desktop and phone.

## 2026-12-14: Design round 3: finishing touches

- **Asked:**
  > PR #8 is merged. Start a new branch from the latest main.
  >
  > Design round 3 of 3: finishing touches, as its own pull request. Don't change any numbers.
  >
  > 1. Chart fixes: Q9's y-axis title was clipped; Q5's campus labels ran into each other. Use short campus names with the median on a second line.
  > 2. Title and intro: a real site title and one-line subtitle, the same title in the browser tab, an SVG favicon in the accent color; one intro paragraph; the "How the numbers are made" box replaced by one sentence linking to Data and methods.
  > 3. Wording: fix grammar slips; a singular and plural helper wherever a count is shown; sentence case throughout; remove developer wording from the intro; short campus names where space is tight, full names in tooltips.
  > 4. Finishing touches: a styled loading message, a friendly error message, empty-state messages (Explore, comparison, results table, Q7 to Q10), a footer with the citation, "Built with Claude Code" and the GitHub link, even spacing in the Explore groups.
  >
  > Check at 1280, 768 and 375 px in light and dark mode with no sideways scrolling. Confirm Q1 to Q10 and Explore are unchanged from main. Add an AGENT_LOG.md entry, then open a pull request titled "Design round 3: finishing touches". Don't merge.
- **Agent produced:** Q9's value-axis title has room on the left, so "Number of sales" is no longer cut off. Q5 labels now use the short campus names with the median on a second line, and each row is taller; the box-plot note still says how many sales are beyond 200 days. Q4 and Q6 use the short names on their axes too; tooltips keep full names. The page title, tab title and the first heading are "College-town home sales", with the subtitle "What homes sell for near America's college campuses". A favicon in the accent color. One intro paragraph replaces the repeated text. The method box is one sentence linking to Data and methods. The footer has the citation, "Built with Claude Code", the library and font credits, and the GitHub link. The script mention moved to Data and methods. Counts go through a singular and plural helper (for example "1 sale has no year built") and verbs agree with the count. The loading message is a styled box with a spinner, and a failed load shows a friendlier message. Empty-state messages appear for comparison places with no sales, for the results table when no place matches, and Q7 to Q10 keep theirs. The Explore groups stretch to match their row's height.
- **Checked or changed:** A headless browser test ran 30 checks. 29 pass: Q1 to Q10 answers, the Explore count, tiles and results table, Insights, and both fonts loaded. The one difference is the Data and methods section, which now has the sentence about `scripts/check_answers.py` that was moved out of the intro. No sideways scrolling at 1280, 768 and 375 px in light and dark mode. The checker still runs. Not yet checked by you. On the live site, look at the title and subtitle, the single intro paragraph, the one-sentence method box, the footer, the Q9 axis title and the Q5 labels. Also check the loading and empty-state messages.

## 2026-12-14: Design round 3: fixes before merge

- **Asked:** Before merging PR #9, fix the loading message, which stayed visible after the data loaded, and fix Q9's crowded month labels on a 375 px phone. Check every other chart's axis labels at 375 px. Push to the same PR, update its description, and don't merge.
- **Agent produced:** A global `[hidden] { display: none !important; }` rule, so hidden elements stay hidden. On phones, the month and bin column charts (Q9 and Q10) rotate their labels and hide any that still collide. The Q10 value labels hide when they collide, and the axis title has more room. The bar charts (Q2, Q4, Q6, Q7, Q8) hide overlapping axis ticks; Q4 has more room on the left on phones. Q3's slope chart puts each city and its rank on two lines on phones, with wider margins, and its column headers are now "All rows" and "Valid prices", so they no longer overlap.
- **Checked or changed:** A browser check confirms the loading message is hidden (display none, zero height) after load at 1280, 768 and 375 px in light and dark mode: 6 of 6 pass. The answer and layout checks still match `main` for Q1–Q10, Explore and Insights; the one difference remains the methods sentence from round 3. Screenshots at 375 px were checked for Q3, Q4, Q8, Q9 and Q10. Q2, Q5, Q6 and Q7 were not re-checked at 375 px after the last change.

## 2026-12-14: Round 9: README for visitors

- **Asked:** PR #9 is merged. Start a new branch from the latest main. Rewrite README.md for people who visit the repository: replace the template title, remove the template's "Start here" section and other template instructions. Start with the site's title, a one-line description and a prominent link to the live site. Cover what the site answers, the main features, the key data rules (with a pointer to Data and methods), how it was built, the repository layout, the dataset citation exactly as in docs/data_description_sheet.md, and the credits and licenses for ECharts, Leaflet, OpenStreetMap and the fonts. Keep it concise and make every statement match the site. Don't change any site files. Add an AGENT_LOG entry, then open a pull request into main. Don't merge it.
- **Agent produced:** A new README.md (about 650 words). It starts with the title, the one-line description and the live-site link. It has short sections for what the site answers, the features, the data rules (valid price, days on market, medians), how it was built (with the rounds of pull requests, `scripts/check_answers.py` as the independent check, and `AGENT_LOG.md` as the prompt log), the repository layout, the dataset citation, and the credits with licenses. The template's "Start here" section, its placeholders and the "Who did what" section are removed. No site file changed.
- **Checked or changed:** Each statement was checked against the site and the data sheet: 11 campuses and 18 cities (the headline numbers), the valid-price rule, the days-on-market definition, Q2 and Q3 using means, the blank-value handling, the Insights section, and the citation text, which matches the data sheet word for word. The licence files named in the credits are in `vendor/`. The README contains no model names. Not checked by you. On GitHub, the README should open with the title and the live-site link. The template text is still in `scripts/README.md` (it says the folder is for scripts that "go here"); that file was not part of this round and is a candidate for a later change.

## 2026-12-15: Final polish

- **Asked:** PR #10 is merged. Start a new branch from the latest main. Final polish, without changing any numbers: fix the empty Explore message box; lay out the Explore cards without large empty areas; end Q1's x-axis at a round value just above the largest bar; widen Q10's campus dropdown; add space after the Insights table and reword the sentence that starts with a digit; rewrite scripts/README.md; remove leftover template text from the repository, outside vendor/ and data/. Check at 1280, 768 and 375 px in light and dark mode, confirm Q1 to Q10 and Explore are unchanged, add an AGENT_LOG entry, and open a pull request titled "Final polish". Don't merge it.
- **Agent produced:**
  - The Explore message now has its own class. It takes no space when empty and has no box or spinner. Only the page-level loading message uses the status class, and a test confirms that exactly one element has it.
  - The Explore cards: Location and Sale stack in one column, Home sits below them, and Ranges runs beside the column. No card is stretched.
  - Q1's axis ends at $1,000,000, the next round value above the largest bar ($889,000).
  - Q10's campus dropdown spans two columns on desktop, so the full name fits.
  - Insights: space between the table and the paragraph after it. The sentence now reads "Two of these five cities have the same median either way: Athens, GA and Gainesville, FL." and no longer starts with a digit.
  - `scripts/README.md` describes what the folder holds now: `check_answers.py`, the standard-library script that computes Q1–Q10 and the Insights figures independently, how to run it, and how its output was compared with the page.
  - Template text removed: the instructions and outline at the top of AGENT_LOG.md, the React and "ask your agent" comments in `pages.yml` (behaviour unchanged), a stale section reference in the checker's docstring, and the scripts README.
- **Checked or changed:** A browser test ran 62 checks across 1280, 768 and 375 px in light and dark mode, all passing. They cover the loading and Explore messages, the single status element, Q1's axis, the Q10 dropdown width, the Insights wording and spacing, and no sideways scrolling. The Q1–Q10 answers and Explore results match `main` (30 of 30 comparisons). The only change to text is the Insights sentence above. The screenshot of Explore at 1280 px was checked by eye. The Q1 and Q10 screenshots were not reviewed by eye. Remaining template-like wording in the log is in old entries describing earlier work, which is left as written. Not yet checked by you.
