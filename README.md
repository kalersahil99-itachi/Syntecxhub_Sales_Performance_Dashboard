# EazyDiner Sales Performance Dashboard

An end-to-end sales analytics project modelled on a restaurant-booking platform like EazyDiner: raw data → cleaning → KPIs and trend analysis → interactive dashboards in **Power BI** and on the **web**.

**Live web dashboard:** https://kalersahil99-itachi.github.io/eazydiner-sales-performance-dashboard/

> **Note:** All data is synthetic sample data generated for this portfolio project. Restaurant names are fictional and the project is not affiliated with EazyDiner.

![Power BI dashboard](images/powerbi_dashboard.png)

## Project tasks covered

| Task | Where |
|---|---|
| Import and clean the raw sales dataset (remove nulls, duplicates) | `powerbi/power_query_cleaning.m` (Power Query) · `scripts/clean_data.py` (Python) |
| Analyse monthly, quarterly and yearly sales trends | Trend chart with Year → Quarter → Month drill-down |
| Identify top-selling and low-performing items | Top 5 / Bottom 5 restaurant charts (`Top 5 Revenue`, `Bottom 5 Revenue` DAX measures) |
| Region-wise and category-wise comparison | Revenue by region, revenue by cuisine, Region × Cuisine matrix |
| KPIs: total revenue, profit, growth rate | KPI cards: Revenue, Profit, Margin %, Bookings, Avg Bill, Growth % |
| Interactive dashboard in Power BI | Year slicer filters every visual; drill-down on the trend chart |

## Dataset

`data/eazydiner_sales_raw.csv` holds 9,760 booking transactions from Jan 2023 to Dec 2025, with deliberate quality problems: 260 duplicate rows, missing values, inconsistent capitalisation and stray spaces.

| Column | Description |
|---|---|
| Booking_ID, Booking_Date, Customer_ID | Transaction identifiers and date |
| Membership, Platform | Prime / Non-Prime, App / Website |
| Region, City | North, South, East, West and 11 cities |
| Cuisine, Restaurant | 6 cuisines (the category), 18 restaurants (the product) |
| Deal_Type, Discount | Instant Discount, Prime Offer, EazyPoints Redemption, No Deal |
| Covers, Bill_Amount | Diners seated and the bill before discount |
| Sales, Profit | Amount paid after discount; platform net take |

## Data cleaning

| Step | Rows affected |
|---|---|
| Removed duplicate bookings | 260 |
| Trimmed text and fixed city capitalisation | ~270 |
| Filled missing Cuisine from the Restaurant | 76 |
| Filled missing Region from the City | 114 |
| Recalculated missing Sales from Bill × (1 − Discount) | 95 |
| Dropped rows still missing date, covers, customer or profit | 261 |
| **Clean rows** | **9,239** |

## Key insights

- Revenue grew **about 17% a year**, from ₹1.10 Cr in 2023 to ₹1.29 Cr in 2024 and ₹1.51 Cr in 2025. Total revenue was ₹3.90 Cr and profit ₹54.4 L, a **13.9% margin**.
- **North** is the largest region with about 37% of revenue; **East** is the smallest at about 10%.
- **Continental** and **Asian** cuisines lead both revenue and margin (15–17%). **Cafe & Desserts** has the lowest margin (about 9.6%).
- Top restaurants: Brew & Bites, Spice Route Kitchen and Sakura Sushi Bar. Lowest: Choco Lab, Malabar Kitchen and Dosa Darbar.
- Seasonality: peaks in December and the Oct–Nov festive season, dips in the Jun–Jul monsoon.

## DAX measures

See `powerbi/dax_measures.dax`.

```DAX
Total Revenue    = SUM(Sales[Sales])
Total Profit     = SUM(Sales[Profit])
Profit Margin %  = DIVIDE([Total Profit], [Total Revenue])
Total Bookings   = DISTINCTCOUNT(Sales[Booking_ID])
Avg Bill         = DIVIDE([Total Revenue], [Total Bookings])
Growth %         = VAR cy = MAX(Sales[Year])
                   VAR cur = CALCULATE([Total Revenue], Sales[Year] = cy)
                   VAR prev = CALCULATE([Total Revenue], Sales[Year] = cy - 1)
                   RETURN DIVIDE(cur - prev, prev)
Top 5 Revenue    = IF(RANKX(ALL(Sales[Restaurant]), [Total Revenue], , DESC) <= 5, [Total Revenue])
Bottom 5 Revenue = IF(RANKX(ALL(Sales[Restaurant]), [Total Revenue], , ASC) <= 5, [Total Revenue])
```

## Web dashboard

`index.html` is a self-contained D3.js version of the dashboard, served through GitHub Pages. It reads the cleaned CSV and offers a year filter, a monthly/quarterly/yearly toggle, a revenue/profit toggle, hover tooltips and the full restaurant ranking.

![Web dashboard](images/web_dashboard.png)

## Rebuild it yourself

```bash
pip install pandas numpy
python scripts/generate_data.py   # writes data/eazydiner_sales_raw.csv
python scripts/clean_data.py      # writes data/eazydiner_sales_clean.csv and data/cleaning_log.csv
```

**Power BI:**

1. Get Data → Text/CSV → `eazydiner_sales_raw.csv`.
2. Open the Advanced Editor and paste `powerbi/power_query_cleaning.m`, updating the file path.
3. Add the measures from `powerbi/dax_measures.dax`.
4. Build the visuals: KPI card, Year slicer, line and clustered column chart (Year/Quarter/Month), Top and Bottom 5 bar charts, region bar chart, cuisine donut and Region × Cuisine matrix.

## Repository structure

```
├── index.html                      # live web dashboard (GitHub Pages)
├── data/
│   ├── eazydiner_sales_raw.csv     # raw data with nulls and duplicates
│   ├── eazydiner_sales_clean.csv   # cleaned data
│   └── cleaning_log.csv
├── scripts/
│   ├── generate_data.py
│   └── clean_data.py
├── powerbi/
│   ├── power_query_cleaning.m
│   └── dax_measures.dax
└── images/
```

## Tools

Power BI (Power Query, DAX) · Python (pandas, NumPy) · D3.js · GitHub Pages
