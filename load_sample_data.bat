@echo off
REM Sample data loader script for Windows

echo Loading sample pollution data to MongoDB...
echo Database: pollution_map
echo Collection: pollution_data
echo.

set "MONGO_URI=mongodb://localhost:27017/pollution_map"
set "JS_SCRIPT=db.pollution_data.insertMany([{location:{type:'Point',coordinates:[77.2090,28.6139]},aqi:152,pm25:95,pm10:180,no2:65,o3:48,so2:25},{location:{type:'Point',coordinates:[77.1984,28.5892]},aqi:98,pm25:52,pm10:95,no2:38,o3:62,so2:15},{location:{type:'Point',coordinates:[77.3210,28.7041]},aqi:175,pm25:112,pm10:210,no2:78,o3:35,so2:30},{location:{type:'Point',coordinates:[77.0690,28.4089]},aqi:65,pm25:35,pm10:60,no2:25,o3:75,so2:8},{location:{type:'Point',coordinates:[77.2833,28.5355]},aqi:128,pm25:78,pm10:155,no2:55,o3:52,so2:20}]);db.pollution_data.createIndex({location:'2dsphere'});db.pollution_data.createIndex({timestamp:1});print('Sample data loaded successfully');"

mongosh "%MONGO_URI%" --quiet --eval "%JS_SCRIPT%"

echo.
echo Sample data loading complete!
echo.
echo Sample data points:
echo 1. New Delhi (Central) - AQI: 152 (Unhealthy)
echo 2. New Delhi (South) - AQI: 98 (Fair)
echo 3. New Delhi (North) - AQI: 175 (Unhealthy)
echo 4. New Delhi (West) - AQI: 65 (Good)
echo 5. New Delhi (East) - AQI: 128 (Moderate)
pause
