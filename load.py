def load_to_snowflake(df):
    sfOptions = {
        "sfURL": "KPHGQLG-AW45242.snowflakecomputing.com",  
        "sfUser": "RUSHIKAMOD28",             
        "sfPassword": "DEMO_PASSWORD",         
        "sfDatabase": "FINANCIAL_DB",
        "sfSchema": "ETL_SCHEMA",
        "sfWarehouse": "ETL_WEREHOUSE",        
        "sfRole": "ACCOUNTADMIN"               
    }

    SNOWFLAKE_SOURCE_NAME = "net.snowflake.spark.snowflake"

    df.write \
        .format(SNOWFLAKE_SOURCE_NAME) \
        .options(**sfOptions) \
        .option("dbtable", "CREDITCARD_TRANSACTIONS") \
        .option("sessionParams", "WAREHOUSE='ETL_Warehouse'") \
        .mode("append") \
        .save()

    
    print("Data loaded successfully into Snowflake.")
