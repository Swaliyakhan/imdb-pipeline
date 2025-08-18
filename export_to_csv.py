from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ExportCSV").getOrCreate()

# Load your cleaned movies data
df = spark.read.parquet("data/processed/movies_with_directors_cleaned.parquet")

# Top directors with count
df.groupBy("primaryName").count() \
  .orderBy("count", ascending=False) \
  .coalesce(1) \
  .write.option("header", True).csv("data/export/top_directors.csv")

# Movies per year
df.groupBy("primaryName", "startYear").count() \
  .orderBy("startYear") \
  .coalesce(1) \
  .write.option("header", True).csv("data/export/director_yearly_counts.csv")

# Genre distribution per director
df.groupBy("primaryName", "genres").count() \
  .coalesce(1) \
  .write.option("header", True).csv("data/export/director_genres.csv")

spark.stop()
