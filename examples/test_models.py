from models import AirPollutionResponse

# Copy-paste that JSON you found into a dictionary
raw_json = {
    "coord": [50, 50],
    "list": [
        {
            "dt": 1605182400,
            "main": {"aqi": 1},
            "components": {
                "co": 201.94, "no": 0.01, "no2": 0.77, "o3": 68.66,
                "so2": 0.64, "pm2_5": 0.5, "pm10": 0.54, "nh3": 0.12
            }
        }
    ]
}

# This is the "Magic" step
# The ** operator "unpacks" the dictionary into the class
report = AirPollutionResponse(**raw_json)

# Now you get autocompletion and safety!
print(f"The AQI is: {report.list[0].main.aqi}")
print(f"The PM2.5 is: {report.list[0].components.pm25}")