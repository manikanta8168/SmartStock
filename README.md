# SmartStock – Retail Demand Forecasting & Inventory Optimization

SmartStock is a data science project that analyzes retail sales data, forecasts product demand, and provides inventory recommendations to help businesses make better stock management decisions.

## Key Features

- **Data Analysis:** Explore and understand retail sales data.
- **Data Preprocessing:** Clean and prepare data for machine learning.
- **Exploratory Data Analysis:** Identify sales patterns and trends.
- **Demand Forecasting:** Predict future product demand using machine learning.
- **Model Evaluation:** Compare machine learning models and evaluate their performance.
- **Inventory Optimization:** Generate reorder recommendations and identify inventory risks.
- **Interactive Dashboard:** Visualize forecasts, inventory insights, and sales information.
- **MySQL Integration:** Retrieve live sales data from a MySQL database.

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- MySQL
- PyMySQL
- Matplotlib
- Jupyter Notebook
- Git & GitHub

## Project Structure

```text
SmartStock/
│
├── dashboard/
│   ├── app.py
│   ├── db_connection.py
│   └── test_connection.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── database.py
│
├── models/
├── notebooks/
├── reports/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/manikanta8168/SmartStock.git
```

2. Navigate to the project directory:

```bash
cd SmartStock
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your MySQL credentials in a `.env` file:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=smartstock
```

5. Create and populate the required MySQL database and tables.

## Run the Dashboard

```bash
streamlit run dashboard/app.py
```

## Project Objective

The main objective of SmartStock is to combine data analysis, machine learning, and database integration to support smarter retail inventory decisions, reduce stock-related risks, and improve demand planning.

## Author

**Manikanta Munakala**

GitHub: [manikanta8168](https://github.com/manikanta8168)

LinkedIn: [Manikanta Munakala](https://linkedin.com/in/manikanta-munakala-dev)
