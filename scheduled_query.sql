/*
The objective is to 
there are two table 1. source table: telecom_calls and other table is aggregagte

1. schedule a query 
2. read the data from both the table insert the first date which is not present starting from the beginging of the telecom_calls
3. Append the data to the final table 
3. Run it for every 5 minutes and the aggregation should be done for every date

*/


-- Run this query before scheduling aggregate query

-- creating a manged table if not exists if the table doesn't exist then it will create it
-- but if exists then it will not do anything
CREATE TABLE IF NOT EXISTS assignments-prodject.telecom_db.daily_call_summary (
  summary_date date,
  region string,
  plan_type string,
  total_calls int64,
  total_duration int64,
  avg_duration float64,
  total_data_mb float64,
  avg_data_mb float64)
partition by summary_date
options(
  description = "a key value pair description for telecom summary",
  labels = [("first","table")],
  require_partition_filter = False

);

with max_date_summary as (
  select coalesce( max(summary_date), date('1900-01-01')) as max_date
  from telecom_db.daily_call_summary
),
min_date_call as (
  select min(call_date) as min_date
  from `telecom_db.telecom_calls`
  where date(call_date) > (select max_date from max_date_summary)
)
-- Aggreate query 
select date(call_date) as summary_date,
        region,
        plan_type,
        count(*) as total_calls,
        sum(duration_seconds) as total_duration ,
        avg(duration_seconds) as avg_duration,
        sum(data_usage_mb) as total_data_mb,
        avg(data_usage_mb) as avg_data_mb 
        
        from `telecom_db.telecom_calls`
where date_diff(date(call_date),date((select min_date from min_date_call)), day) =1
group by date(call_date), region, plan_type;


