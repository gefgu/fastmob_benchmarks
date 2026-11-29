import time
from pyspark.sql import SparkSession, functions as F, types as T

path = 'data/geolife_full_locid_30gb.csv'
spark = (
    SparkSession.builder
    .appName('geolife-radius-of-gyration-30gb')
    .master('local[*]')
    .config('spark.sql.shuffle.partitions', '96')
    .config('spark.sql.adaptive.enabled', 'true')
    .config('spark.ui.enabled', 'false')
    .getOrCreate()
)
spark.sparkContext.setLogLevel('WARN')
schema = T.StructType([
    T.StructField('user', T.StringType()),
    T.StructField('check-in_time', T.StringType()),
    T.StructField('latitude', T.DoubleType()),
    T.StructField('longitude', T.DoubleType()),
    T.StructField('location_id', T.StringType()),
])
points = (
    spark.read.schema(schema).option('header', 'true').option('mode', 'PERMISSIVE')
    .csv(path)
    .select('user', 'latitude', 'longitude')
    .where(
        F.col('user').isNotNull()
        & F.col('latitude').isNotNull() & ~F.isnan('latitude')
        & F.col('longitude').isNotNull() & ~F.isnan('longitude')
    )
)
centers = points.groupBy('user').agg(
    F.avg('latitude').alias('center_lat'),
    F.avg('longitude').alias('center_lng'),
)
p = points.join(centers, 'user')
lat = F.radians('latitude')
center_lat = F.radians('center_lat')
dlat = lat - center_lat
dlng = F.radians(F.col('longitude') - F.col('center_lng'))
a = (
    F.sin(dlat / F.lit(2.0)) ** 2
    + F.cos(lat) * F.cos(center_lat) * F.sin(dlng / F.lit(2.0)) ** 2
)
a = F.least(F.lit(1.0), F.greatest(F.lit(0.0), a))
distance_km = F.lit(2.0 * 6371.0088) * F.asin(F.sqrt(a))
result = p.withColumn('distance_sq', distance_km ** 2).groupBy('user').agg(
    F.sqrt(F.avg('distance_sq')).alias('radius_of_gyration')
)
start = time.perf_counter()
rows = result.collect()  # materialize the lazy plan and compute the measure
elapsed = time.perf_counter() - start
print(f'computation_seconds={elapsed:.3f}')
print(f'users={len(rows)}')
spark.stop()
