import snowflake.connector

def setup_snowflake():
    conn = snowflake.connector.connect(
        user='RUSHIKAMOD28',            
        password='DEMO_PASSWORD',        
        account='DEMO_ACCOUNT.snowflakecomputing.com', 
        warehouse='ETL_Warehouse',       
        role='ACCOUNTADMIN'              
    )
    cs = conn.cursor()
    try:
        
        cs.execute("CREATE DATABASE IF NOT EXISTS FINANCIAL_DB")
        cs.execute("USE DATABASE FINANCIAL_DB")

        cs.execute("CREATE SCHEMA IF NOT EXISTS ETL_SCHEMA")
        cs.execute("USE SCHEMA ETL_SCHEMA")

        create_table_sql = """
        CREATE TABLE IF NOT EXISTS CREDITCARD_TRANSACTIONS (
            Time FLOAT,
            V1 FLOAT,
            V2 FLOAT,
            V3 FLOAT,
            V4 FLOAT,
            V5 FLOAT,
            V6 FLOAT,
            V7 FLOAT,
            V8 FLOAT,
            V9 FLOAT,
            V10 FLOAT,
            V11 FLOAT,
            V12 FLOAT,
            V13 FLOAT,
            V14 FLOAT,
            V15 FLOAT,
            V16 FLOAT,
            V17 FLOAT,
            V18 FLOAT,
            V19 FLOAT,
            V20 FLOAT,
            V21 FLOAT,
            V22 FLOAT,
            V23 FLOAT,
            V24 FLOAT,
            V25 FLOAT,
            V26 FLOAT,
            V27 FLOAT,
            V28 FLOAT,
            Amount FLOAT,
            fraud_flag INT,
            is_high_amount INT,
            TransactionTime TIMESTAMP_LTZ
        )
        """
        cs.execute(create_table_sql)
        print("Database, schema, and table are set up successfully.")
    finally:
        cs.close()
        conn.close()

if __name__ == "__main__":
    setup_snowflake()
