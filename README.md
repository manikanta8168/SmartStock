# SmartStock – Retail Demand Forecasting & Inventory Optimization

## Project Overview
SmartStock is a retail analytics system designed to forecast product demand and optimize inventory levels. It uses Machine Learning, Python, MySQL, and Streamlit to help retailers make data-driven inventory decisions.

## Key Features
- Retail sales data analysis.
- Demand forecasting using Machine Learning.
- Random Forest model for demand prediction.
- Inventory optimization and reorder recommendations.
- Store-wise and product-wise demand analysis.
- Interactive Streamlit dashboard.
- MySQL database integration.
- Live sales analytics and visualizations.

## Technology Stack
- **Programming:** Python
- **Machine Learning:** Scikit-learn
- **Data Analysis:** Pandas, NumPy
- **Database:** MySQL
- **Database Connectivity:** PyMySQL
- **Dashboard:** Streamlit
- **Model Storage:** Joblib

## Project Structure
```text
smartstock/
│
├── dashboard/
│   ├── app.py
│   ├── db_connection.py
│   ├── test_connection.py
│   ├── category_summary.csv
│   └── store_summary.csv
│
├── database/
│   └── database.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── best_random_forest.pkl
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── reports/
│
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd smartstock
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure MySQL:
   - Create a database named `smartstock`.
   - Create the required `stores`, `products`, and `sales` tables.
   - Configure your MySQL credentials in `dashboard/db_connection.py`.

5. Run the dashboard:

```bash
streamlit run dashboard/app.py
```

## Dashboard Modules
1. Business Overview
2. Demand Category Analysis
3. Store-wise Inventory Analysis
4. Top Product Families by Forecast Demand
5. Inventory Recommendations
6. Sales Forecast Preview
7. Live MySQL Sales Data
8. Store-wise Sales Analysis
9. Category-wise Sales Analysis
10. Daily Sales Trend

## Project Objective
To improve retail inventory planning by combining demand forecasting, inventory optimization, and database-driven sales analytics.

## Author
Manikanta Munakala