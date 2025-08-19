from pyspark.sql.functions import col, when, to_timestamp

def transform_data(df):
    # Converting 'Time' to timestamp
    df = df.withColumn("TransactionTime", to_timestamp(col("Time")))
    
    # Droping rows with null values
    df_clean = df.dropna()
    
    # Giving Flag to high amount transactions (>5000)
    df_transformed = df_clean.withColumn(
        "is_high_amount",
        when(col("Amount") > 5000, 1).otherwise(0)
    )
    
    # Renaming 'Class' to 'fraud_flag'
    df_final = df_transformed.withColumnRenamed("Class", "fraud_flag")
    
    return df_final
