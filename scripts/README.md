# scripts/

`check_answers.py` is an independent check on the site's numbers. It is a Python 3 script that uses only the standard library, so there is nothing to install. It reads `data/college_town_home_sales.csv` and computes, separately from the page's own code:

- the answers to Q1 to Q6;
- the answers to Q7 to Q10, at the settings the page is tested with;
- the Explore filter cases, with their counts, medians and map totals, and the comparison and results-table figures for them;
- the Insights part 1 figures: the effect of the valid-price rule on the mean and median, and the five cities whose mean moves most.

The script follows the rules in the Data and methods section of `index.html`. Money and percentages are rounded half up, as on the page. It never writes to the dataset or to any other file.

## Run it

From the repository root:

```bash
python3 scripts/check_answers.py
```

It prints each result. Add `--json` to print the Q7 to Q10, Explore and Insights results as JSON instead.

## How its output was checked against the page

Each round of changes was checked with a headless-browser test. The test opened `index.html`, read the numbers the page shows (the answers, the Explore counts, tiles and tables, the comparison, and the Insights table), and compared them with this script's output. A mismatch would fail the test. Every number that was compared matched in the rounds logged in `AGENT_LOG.md`. The browser test scripts ran in a scratch folder and are not part of the repository.
