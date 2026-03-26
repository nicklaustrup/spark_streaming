# Author: Nick Laustrup
# Date: 3/25/2026
# PySpark Structured Streaming
from pyspark.sql import SparkSession, functions as F
from pyspark.sql.types import StructType, StructField, StringType, DoubleType


def main():
    spark = SparkSession.builder.appName("Structured Streaming").getOrCreate()
    print("=" * 100)

    
    # Define schema using StructType
    schema = StructType([
        StructField("device_id", StringType(), True),
        StructField("timestamp", StringType(), True),
        StructField("temperature", DoubleType(), True),
    ])
    
    # Load stream data
    stream_df = (
        spark.readStream
        .schema(schema)
        .json("./temp_input/")
    )
    
    # Apply transformations
    select_df = (
        stream_df
        .select(stream_df.device_id, stream_df.temperature)
        .filter(stream_df.temperature > 70)
    )
        
        
    query = (
        select_df.writeStream
        .outputMode("append")
        .format("console")
        .option("truncate", "false")
        .start()
    )
    
    print("=" * 100)
    query.awaitTermination()
    spark.stop()

if __name__ == '__main__':
    main()