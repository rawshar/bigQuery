# weather-data-processing
1. Go to the https://openweathermap.org/api/forecast5?collection=current_forecast and get the : Call 5 day / 3 hour forecast data
2. Use the API keys provided there in the website
3. Create the required bucket in the gcs
4. Start a airflow cluster and make sure it is running
5. got the the console in the gcp for the airflow and click on the open dags folder
6. Upload the two dag there with updated account details and the bucket details 
7. Upload the script to the script directory you will create in the gcp bucket
8. 