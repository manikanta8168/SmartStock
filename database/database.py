from dashboard.db_connection import get_connection


def get_sales_data():
    connection = get_connection()

    query = """
        SELECT
            s.sale_id,
            st.store_name,
            p.product_name,
            p.category,
            s.sales_date,
            s.units_sold
        FROM sales s
        JOIN stores st ON s.store_id = st.store_id
        JOIN products p ON s.product_id = p.product_id
    """

    try:
        import pandas as pd
        data = pd.read_sql(query, connection)
        return data
    finally:
        connection.close()