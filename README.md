---

# Competitor Benchmarking Dashboard

## Project Overview

This project provides a **Competitor Benchmarking Dashboard** to analyze pricing, discounts, and product offerings of rival brands. The dashboard allows users to make **data-driven decisions** for pricing strategy, marketing, and product positioning.

The data is sourced via **web scraping** of competitor websites and consolidated into a structured dataset for analysis.

---

## Features

* **Dynamic Dashboard** using Streamlit
* **Filters** for brand selection and price range
* **Pricing Analysis**:

  * Average, minimum, and maximum prices
  * Price distribution histogram
  * Scatter plot of price vs discount %
* **Discount Analysis**:

  * Average discount % per brand
  * Discount comparisons between competitors
* **Interactive Data Table** to explore all products

---

## Dataset Structure

The dataset is stored in `competitor_benchmark.csv` with the following columns:

| Column Name              | Description            |
| ------------------------ | ---------------------- |
| `brand`                  | Competitor brand name  |
| `product name`           | Product title          |
| `discount %`             | Discount percentage    |
| `original price (PKR)`   | Original product price |
| `discount (PKR)`         | Discount amount in PKR |
| `discounted price (PKR)` | Price after discount   |

---

## Project Workflow

1. **Data Scraping**
   Scrape product names, prices, and discounts from competitor websites using Python and BeautifulSoup.

2. **Data Cleaning**

   * Remove commas from numeric columns
   * Convert price and discount columns to numeric
   * Add `brand` column for differentiation

3. **Data Consolidation**
   Combine datasets from multiple competitors into a single CSV:

   ```python
   import pandas as pd

   bs = pd.read_csv("data/bs_raw.csv").assign(brand="Bonanza Satrangi")
   jj = pd.read_csv("data/jj_raw.csv").assign(brand="Junaid Jamshed")

   benchmark = pd.concat([bs, jj], ignore_index=True)
   benchmark.to_csv("data/competitor_benchmark.csv", index=False)
   ```

4. **Dashboard Development**

   * Built with **Streamlit**
   * Interactive filters for brand and price range
   * Visualizations for pricing, discount, and product comparison

---

## How to Run the Dashboard

1. Clone this repository:

```bash
git clone <repo-url>
cd competitor-benchmark-dashboard
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run Streamlit:

```bash
streamlit run dashboard/app.py
```

4. Open the browser at the link provided by Streamlit (usually `http://localhost:8501`).

---

## Dependencies

* Python 3.8+
* Pandas
* Streamlit
* Matplotlib
* BeautifulSoup4 (for data scraping)
* Requests (for scraping)

---

## File Structure

```
competitor-benchmark-dashboard/
│
├─ data/
│   ├─ bs_raw.csv
│   ├─ jj_raw.csv
│   └─ competitor_benchmark.csv
│
├─ dashboard/
│   └─ app.py
│
├─ scrapper/
│   └─ scrape_competitors.py
│
├─ README.md
└─ requirements.txt
```

---

## Future Improvements

* Add **interactive Plotly charts** for hover insights
* Include **category and product type filters**
* Automate **scheduled data scraping** for updated insights
* Calculate **market share by product pricing tier**

---

## Author

**Zubair Naseer** – AI Engineer

---
