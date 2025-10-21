import findspark
findspark.init()

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark = SparkSession.builder.appName("my_spark").getOrCreate()

movies = spark.read.csv("/data/input/movies.csv", 
            inferSchema=True,
            header=True)

ratings = spark.read.csv("/data/input/ratings.csv", 
            inferSchema=True,
            header=True)

movies_genres_df = movies \
    .withColumn("genre_array", split(col("genres"), "\\|")) \
    .withColumn("genre", explode(col("genre_array"))) \
    .filter(col("genre") != "(no genres listed)") \
    .select("movieId", "title", "genre")

ratings_with_genres = ratings \
    .join(movies_genres_df, "movieId") \
    .select(
        "userId", 
        "movieId", 
        "rating", 
        "timestamp", 
        "title", 
        "genre"
    )

genre_ratings_count = ratings_with_genres \
    .groupBy("genre") \
    .agg(
        count("rating").alias("total_ratings"),
        count_distinct("userId").alias("unique_users"),
        count_distinct("movieId").alias("unique_movies"),
        avg("rating").alias("average_rating")
    ) \
    .orderBy(desc("total_ratings"))

top_10_genres = genre_ratings_count.limit(10)

output_path = "/data/output/top_10_genres"
top_10_genres \
.write \
.mode("overwrite") \
.option("header", "true") \
.csv(output_path)

spark.stop()
