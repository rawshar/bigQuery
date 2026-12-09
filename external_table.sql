/*
Important things to note
- you can use create if not exists external table or create or replace external table 
- below table is external table
- struct data is important and see the latittude or longitude and their data type
- with partition columns  hive stype partition /date=2024-08-09/data1.json is actual example as see in the gs
- uris is the important gs:// is important
- hive_partition_uri_prefix is as important 
- uris tells BigQuery where to find the files.
- hive_partition_uri_prefix tells BigQuery where the Hive-style partition directory structure begins.
-if you add a new partition you don't need to refresh the bq table it will take up the partition automaticall that's why you have hive partition uri prefix and the uri 
*/

CREATE OR REPLACE EXTERNAL TABLE test_data.lyft_data_bronze (
  price_usd float64,
  end_time Timestamp,
  start_location struct<latitude float64, longitude float64>,
  end_location struct<latitude float64, longitude float64>,
  distance_miles float64, 
  driver_id string,
  start_time timestamp,
  user_id string,
  ride_id string
)
with partition columns (date DATE)
OPTIONS (
  format='json', uris = ['gs://bq_raw/lyft_data/date=*'],
  description = "a key value pair description for lyft data",
  hive_partition_uri_prefix = 'gs://bq_raw/lyft_data/');

  SELECT distinct date FROM test_data.lyft_data_bronze;
