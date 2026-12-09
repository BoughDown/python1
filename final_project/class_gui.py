"""
Final Project Class - Tommy Bough

Document that creates a viable class for the labels, entry boxes, buttons, as well as the API.
"""

# Imports all programs needed to run.
import tkinter as tk
import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry
from helper_functions import compass

# Creates lists to put labels into.
temperature_labels = []
rainfall_labels = []
snowfall_labels = []
wind_speed_labels = []
wind_direction_labels = []

class APIInterface:
    """
    Provides entry boxes and labels that directs the user to input latitudes and longitudes as well as a calculation function to convert latitudes and longitudes into weather results.
    
    Parameters:
        GUI: Tkinter object
    """

    def __init__(self, gui):

        # Creating variables as strings to save user entries.
        self.latitude_value = tk.StringVar()

        self.longitude_value = tk.StringVar()

        # Creates all labels and entries needed for weather finder to function.
        self.longitude_label = tk.Label(gui, 
                                                text = "Longitude", 
                                                bg = '#00008b',
                                                fg = '#ffffff',
                                                font = ("Times New Roman", 12, "bold"))
        self.longitude_label.place(x = 800, y = 200)

        self.longitude_entry = tk.Entry(gui,
                                                textvariable = self.longitude_value)
        self.longitude_entry.place(x = 770, y = 230)

        self.latitude_label = tk.Label(gui,     
                                                text = "Latitude", 
                                                bg = '#00008b',
                                                fg = '#ffffff',
                                                font = ("Times New Roman", 12, "bold"))
                                            
        self.latitude_label.place(x = 300, y = 200)

        self.latitude_entry = tk.Entry(gui,
                                                textvariable = self.latitude_value)
        self.latitude_entry.place(x = 270, y = 230)

        self.error = tk.Label(gui, 
                                    text = 'Error: Invalid Entry',
                                    bg = '#000000',
                                    fg = '#990000',
                                    font = ('Times New Roman', 15, 'bold'))

        self.results = tk.Label(gui, 
                                        text = "Weather Results Per Day",
                                        bg = '#00008b',
                                        fg = '#ffffff',
                                        font = ("Times New Roman", 12, "bold"))
        self.results.place(x = 500, y = 265)

        # Creates for loops for each weather category scraped from the web.
        for i in range(0, 4):
            self.temperature_i = tk.Label(gui, 
                                                bg = '#00008b',
                                                fg = '#ffffff',
                                                text = "Average Temperature")
            self.temperature_i.place(x = 300 + (150 * i), y = 330)
            # Appends each label to a list once created to add the data later on.
            temperature_labels.append(self.temperature_i)

        for i in range(0, 4):
            self.rainfall_i = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg         = '#ffffff',
                                    text = "Total Rainfall")
            self.rainfall_i.place(x = 300 + (150 * i), y = 360)
            rainfall_labels.append(self.rainfall_i)

        for i in range(0, 4):
            self.snowfall_i = tk.Label(gui, 
                                bg = '#00008b',
                                fg = '#ffffff',
                                text = "Total Snowfall")
            self.snowfall_i.place(x = 300 + (150 * i), y = 390)
            snowfall_labels.append(self.snowfall_i)

        for i in range(0, 4):
            self.wind_speed_i = tk.Label(gui, 
                                  bg = '#00008b',
                                  fg = '#ffffff',
                                  text = "Average Wind Speed")
            self.wind_speed_i.place(x = 300 + (150 * i), y = 420)
            wind_speed_labels.append(self.wind_speed_i)

        for i in range(0, 4):
            self.wind_direction_i = tk.Label(gui, 
                                      bg = '#00008b',
                                      fg = '#ffffff',
                                      text = "Average Wind Direction")
            self.wind_direction_i.place(x = 300 + (150 * i), y = 450)
            wind_direction_labels.append(self.wind_direction_i)

        for i in range(0, 3):
            self.day_i = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = f"{72 - (24 * i)} Hours Ago")
            self.day_i.place(x = 300 + (150 * i), y = 300)

        self.today = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "Today")
        self.today.place(x = 750, y = 300)

        self.calculate = tk.Button(gui,
                            text = "Calculate", 
                            background = "#990000",
                            fg = '#FFFFFF',
                            command = self.calculation)
        self.calculate.place(x = 550, y = 230)

    def calculation(self):
        """
        Sends the latitude and longitude into the API and returns back the information found.
        """
        # Grabs the users values from longitude and latitude entry boxes.
        latitude = self.latitude_value.get()
        longitude = self.longitude_value.get()

        try:
            # Makes latitude and longitude float objects to keep decimals.
            latitude = float(latitude)
            longitude = float(longitude)

            if -90 <= latitude and latitude <= 90 and -180 <= longitude and longitude <= 180:
                cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
                retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
                openmeteo = openmeteo_requests.Client(session = retry_session)

                # Make sure all required weather variables are listed here
                url = "https://api.open-meteo.com/v1/forecast"
                params = {
                    "latitude": latitude,
                    "longitude": longitude,
                    "daily": ["temperature_2m_mean", "rain_sum", "snowfall_sum", "wind_direction_10m_dominant", "wind_speed_10m_mean"],
                    "hourly": ["temperature_2m", "rain", "snowfall", "wind_speed_10m", "wind_direction_10m"],
                    "past_days": 3,
                    "forecast_days": 1,
                    "wind_speed_unit": "mph",
                    "temperature_unit": "fahrenheit",
                    "precipitation_unit": "inch",
                }
                responses = openmeteo.weather_api(url, params = params)

                # Process first location. Add a for-loop for multiple locations or weather models
                response = responses[0]
                print(f"Coordinates: {abs(response.Latitude())}°{'S' if response.Latitude() < 0 else 'N'} {abs(response.Longitude())}°{'W' if response.Longitude() < 0 else 'E'}")
                print(f"Elevation: {response.Elevation()} m asl")
                print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

                # Process daily data. The order of variables needs to be the same as requested.
                daily = response.Daily()
                daily_temperature_2m_mean = daily.Variables(0).ValuesAsNumpy()
                daily_rain_sum = daily.Variables(1).ValuesAsNumpy()
                daily_snowfall_sum = daily.Variables(2).ValuesAsNumpy()
                daily_wind_direction_10m_dominant = daily.Variables(3).ValuesAsNumpy()
                daily_wind_speed_10m_mean = daily.Variables(4).ValuesAsNumpy()

                daily_data = {
                    "date": pd.date_range(
                        start = pd.to_datetime(daily.Time(), unit = "s", utc = True),
                        end =  pd.to_datetime(daily.TimeEnd(), unit = "s", utc = True),
                        freq = pd.Timedelta(seconds = daily.Interval()),
                        inclusive = "left"
                    )
                }

                # Creates for loops for each weather category and grabs each variable from the API.
                i = 0
                for temp in daily_temperature_2m_mean.flat:
                    # Inserts the given data into the index of the corresponding labels list.
                    temperature_labels[i].configure(text = f'{int(temp)} °F')
                    i += 1

                i = 0
                for rain in daily_rain_sum.flat:
                    rainfall_labels[i].configure(text = f'{int(rain)} in')
                    i += 1

                i = 0
                for snow in daily_snowfall_sum.flat:
                    snowfall_labels[i].configure(text = f'{int(snow)} in')
                    i += 1

                i = 0
                for wind_speed in daily_wind_speed_10m_mean.flat:
                    wind_speed_labels[i].configure(text = f'{int(wind_speed)} mph')
                    i += 1

                i = 0
                for wind_direction in daily_wind_direction_10m_dominant.flat:
                    wind_direction_labels[i].configure(text = f'{compass(wind_direction)}')
                    i += 1

                with open("final.log", "a") as stream:
                    stream.write(f"{latitude} Latitude, {longitude} Longitude\n")
                    for i in range(4):
                        stream.write(
                            f"{temperature_labels[i].cget('text')}, "
                            f"{rainfall_labels[i].cget('text')} rain, "
                            f"{snowfall_labels[i].cget('text')} snow, "
                            f"{wind_speed_labels[i].cget('text')}, "
                            f"{wind_direction_labels[i].cget('text')}\n"
                        )
                    stream.write("\n")

            else:
                raise ValueError

        # Raises an error when longitude or latitude is not in the correct range.
        except ValueError as e:
            self.error.place(x = 500, y = 180)
            print(e)

        # Raises an error when longitude or latitude is not a numeric value.
        except TypeError as e:
            self.error.place(x = 500, y = 180)
            print(e)

        # Removes error when values are fixed.
        else:
            self.error.place_forget()

