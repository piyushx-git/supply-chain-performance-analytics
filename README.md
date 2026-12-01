# Supply Chain Performance Analytics

An end-to-end data analytics project exploring supply chain operations using 180,519 historical order records. The project focuses on delivery performance, regional analysis, product replenishment burden, market performance and customer segmentation.

Built using Python, Pandas, DuckDB, SQL, Streamlit and Plotly.

## 1. Project Overview

Supply chain operations involve several interconnected activities, from processing customer orders to delivering products. Analysing these activities helps businesses identify operational issues and make better decisions.

This project explores historical order data to understand delivery-risk patterns, compare shipping performance, evaluate product-level replenishment burden and identify valuable customer segments.

## 2. Business Questions

The analysis aims to answer the following questions:

- Which shipping modes have the highest delivery-risk percentages?
- Which geographical regions experience higher delivery risk?
- Which products have a higher estimated replenishment burden?
- How do delivery performance and profitability differ across markets?
- Which customers contribute most to revenue based on their purchasing behaviour?

## 3. Dataset

**Dataset:** DataCo Smart Supply Chain Dataset

**Source:** [Kaggle – DataCo Smart Supply Chain](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)

| Detail | Description |
|---|---|
| Total records | 180,519 |
| Original columns | 53 |
| Columns used | 44 |
| Domain | Supply Chain and Logistics |

**Data preparation:** Customer-related personal information columns, including names, email addresses, passwords and address fields, are excluded when loading the dataset for analysis.

## 4. Technology Stack

| Tool | Application |
|---|---|
| Python | Data processing |
| Pandas | Data loading and manipulation |
| DuckDB | Local analytical database |
| SQL | Data analysis and business calculations |
| Streamlit | Interactive dashboard |
| Plotly | Charts and visualisations |
| Jupyter Notebook | Exploratory data analysis |
| Matplotlib and Seaborn | Notebook visualisations |

## 5. Project Structure

```text
Supply Chain Performance Analytics/
│
├── data/
│   └── Dataset files
│
├── screenshots/
│   ├── 01-dashboard-overview.webp
│   ├── 02-regional-delivery-heatmap.webp
│   ├── 03-customer-rfm-segmentation.webp
│   └── 04-product-replenishment-burden.webp
│
├── analysis.ipynb
├── app.py
├── db.py
├── download_data.py
├── queries.sql
├── README.md
└── .gitignore
```

## 6. Analysis and Methodology

### 6.1 Shipping Mode Performance

Evaluated order volumes, delivery-risk percentages and average shipping delays across different shipping modes.

### 6.2 Regional Delivery Analysis

Compared delivery-risk percentages across regions and shipping modes to identify geographical patterns.

### 6.3 Product Replenishment Analysis

Developed an estimated replenishment-burden metric using average order quantity and average actual shipping time. SQL window functions were used to rank products into risk quartiles.

### 6.4 Market Performance

Compared order volumes, on-time percentages, average profit ratios and geographical coverage across different markets.

### 6.5 Customer Segmentation Using RFM

Applied Recency, Frequency and Monetary analysis to group customers according to their purchasing behaviour.

The analysis classifies customers into four segments:

- Champions
- Loyal
- At Risk
- Lost

## 7. SQL Concepts Applied

The project uses several SQL concepts, including:

- Aggregate functions: COUNT, SUM, AVG and ROUND
- Conditional logic using CASE WHEN
- GROUP BY and HAVING
- Common Table Expressions (CTEs)
- Window functions using NTILE()
- Date parsing using STRPTIME()
- Date calculations using DATE_DIFF()
- CROSS JOIN
- DISTINCT and parameterised filtering

## 8. Key Findings

1. **Shipping performance:** First Class had the highest delivery-risk percentage at 95.3%, while Standard Class had the lowest at 38.1% in the analysed dataset.

2. **Regional patterns:** The regional analysis showed that delivery-risk percentages varied across combinations of regions and shipping modes.

3. **Product replenishment:** The replenishment-burden analysis highlighted products with relatively higher combinations of average order quantity and shipping time.

4. **Market performance:** On-time percentages and average profit ratios were broadly similar across markets, suggesting that delivery challenges should also be investigated at the shipping-mode and process levels.

5. **Customer segmentation:** RFM analysis identified different customer groups based on recency, purchase frequency and monetary contribution, helping highlight potential customer-retention priorities.

## 9. Interactive Dashboard

The project includes a Streamlit dashboard with Plotly visualisations to explore supply chain performance.

### 9.1 Dashboard Overview

Displays overall order volume, delivery-risk rate, shipping modes and shipping-mode performance.

![Dashboard Overview](screenshots/01-dashboard-overview.webp)

### 9.2 Regional Delivery Performance

A heatmap comparing delivery-risk percentages across geographical regions and shipping modes.

![Regional Delivery Heatmap](screenshots/02-regional-delivery-heatmap.webp)

### 9.3 Customer RFM Segmentation

Visualises customer distribution across RFM segments and the revenue contribution of each segment.

![Customer RFM Segmentation](screenshots/03-customer-rfm-segmentation.webp)

### 9.4 Product Replenishment Analysis

Highlights the products with the highest estimated replenishment burden based on average order quantity and shipping time.

![Product Replenishment Burden](screenshots/04-product-replenishment-burden.webp)

**Dashboard features:**

- Overall order and delivery-risk metrics
- Shipping-mode performance
- Regional delivery-risk heatmap
- Product replenishment-burden analysis
- Market performance
- Customer segmentation
- Category-filtered delivery-risk records

## 10. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/piyushx-git/supply-chain-performance-analytics.git
cd supply-chain-performance-analytics
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install pandas duckdb streamlit plotly matplotlib seaborn jupyter
```

### Step 4: Download the dataset

Configure your Kaggle API credentials locally and run:

```bash
python download_data.py
```

Ensure the downloaded dataset is placed in the project's `data/` directory.

### Step 5: Run the dashboard

```bash
streamlit run app.py
```

### Step 6: Open the analysis notebook

```bash
jupyter notebook analysis.ipynb
```

## 11. Project Limitations

- The dataset does not contain actual inventory stock levels. Therefore, the replenishment-burden metric is an estimate, not an actual stockout or reorder prediction.
- Market is used for market-level performance analysis because a dedicated supplier entity is not available.
- RFM frequency is calculated using distinct purchase dates, rather than unique order IDs.
- The recency calculation uses the maximum order date in the dataset as its reference date.
- Delivery-risk percentages use the dataset's `Late_delivery_risk` field and should not automatically be interpreted as verified actual late deliveries.
- The project analyses historical data and does not provide real-time supply chain monitoring.

## 12. Future Enhancements

- Add more operational performance indicators.
- Improve dashboard filtering and visual presentation.
- Develop additional business recommendations.
- Explore datasets containing actual inventory and stock-level information.
- Expand customer and product-level analysis.

---

**Project Focus:** Data Analytics | Supply Chain Operations | SQL | Business Intelligence