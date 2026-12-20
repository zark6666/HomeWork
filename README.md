# Footwear Sales & Pricing Analysis

## Demo Link
- Code / Script: [analysis.py](https://github.com/zark6666/HomeWork/blob/main/analysis.py)

## Table of Contents
- [Business Understanding](#business-understanding)
- [Data Understanding](#data-understanding)
- [Screenshots of Visualizations/Results](#screenshots-of-visualizationsresults)
- [Technologies](#technologies)
- [Setup](#setup)
- [Approach](#approach)
- [Status](#status)
- [Credits](#credits)

## Business Understanding
Footwear retailers and e-commerce brands compete heavily on price, brand positioning, and customer ratings across categories such as running, casual, and sneakers. This project delivers an exploratory data analysis of shoe listings to answer three measurable questions:

1. **Brand & Price Comparison:** How do average `sale_price` and discount percentages compare across the top 10 shoe `brand` names?
2. **Rating vs. Price Relationship:** Is there a measurable correlation between a shoe's `sale_price` and its average customer `rating`?
3. **Top-Performing Categories:** Which shoe `category` (`Running`, `Casual`, `Sneakers`, etc.) generates the highest volume of customer `reviews` and highest average ratings?

## Data Understanding
- **Dataset:** `data/raw/shoes_dataset.csv` (500 footwear listings across 10 brands and 7 categories).
- **Key Columns (Data Dictionary — 5 Key Columns):**

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `brand` | String (`object`) | Manufacturer or brand name of the shoe (e.g., `Nike`, `Adidas`, `Puma`). |
| `category` | String (`object`) | Type or style of footwear (e.g., `Running`, `Sneakers`, `Loafers`). |
| `sale_price` | Float (`float64`) | Selling price of the shoe after any discounts. |
| `rating` | Float (`float64`) | Average customer rating score (`1.0` to `5.0`). |
| `reviews` | Integer (`int64`) | Total number of customer reviews submitted for the product. |

## Screenshots of Visualizations/Results

### 1. Average Sale Price & Discount by Top 10 Brands
![Average Sale Price and Discount by Brand](reports/figures/price_by_brand.png)

### 2. Sale Price vs. Customer Rating Correlation
![Sale Price vs Customer Rating](reports/figures/price_vs_rating.png)

### 3. Review Volume vs. Average Rating by Footwear Category
![Review Volume and Average Rating by Category](reports/figures/top_categories.png)

## Technologies
- **Language & Environment:** Python 3, Jupyter Notebook / Google Colab
- **Data & Visualization:** pandas, NumPy, Matplotlib, Seaborn
- **Version Control & Hosting:** Git, GitHub

## Setup
```bash
git clone [https://github.com/](https://github.com/)<your-username>/shoes-sales-analysis.git
cd shoes-sales-analysis
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install pandas numpy matplotlib seaborn
python analysis.py
