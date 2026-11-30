"""
Final Project Class - Tommy Bough

Document that creates a viable class so the project is more portable.
"""

import tkinter as tk
import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry

class APIInterface:
    """
    Provides entry boxes and labels that directs the user to input latitudes and longitudes as well as a calculation function to convert latitudes and longitudes into weather results.
    
    Parameters:
        Gui: Tkinter object
    """

    def __init__(self, gui):

        self.latitude_value = tk.StringVar()

        self.longitude_value = tk.StringVar()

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

        self.day_0 = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "72 Hours Ago")
        self.day_0.place(x = 300, y = 300)

        self.day_1 = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "48 Hours Ago")
        self.day_1.place(x = 450, y = 300)

        self.day_2 = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "24 Hours Ago")
        self.day_2.place(x = 600, y = 300)

        self.day_3 = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "Today")
        self.day_3.place(x = 750, y = 300)
        
        self.temperature_0 = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "Average Temperature")
        self.temperature_0.place(x = 300, y = 330)

        self.temperature_1 = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "Average Temperature")
        self.temperature_1.place(x = 450, y = 330)

        self.temperature_2 = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "Average Temperature")
        self.temperature_2.place(x = 600, y = 330)

        self.temperature_3 = tk.Label(gui, 
                                    bg = '#00008b',
                                    fg = '#ffffff',
                                   text = "Average Temperature")
        self.temperature_3.place(x = 750, y = 330)

        self.rainfall_0 = tk.Label(gui, 
                                bg = '#00008b',
                                fg = '#ffffff',
                                text = "Total Rainfall")
        self.rainfall_0.place(x = 300, y = 360)

        self.rainfall_1 = tk.Label(gui, 
                                bg = '#00008b',
                                fg = '#ffffff',
                                text = "Total Rainfall")
        self.rainfall_1.place(x = 450, y = 360)

        self.rainfall_2 = tk.Label(gui, 
                                bg = '#00008b',
                                fg = '#ffffff',
                                text = "Total Rainfall")
        self.rainfall_2.place(x = 600, y = 360)

        self.rainfall_3 = tk.Label(gui, 
                                bg = '#00008b',
                                fg = '#ffffff',
                                text = "Total Rainfall")
        self.rainfall_3.place(x = 750, y = 360)

        self.snowfall_0 = tk.Label(gui, 
                                bg = '#00008b',
                                fg = '#ffffff',
                                text = "Total Snowfall")
        self.snowfall_0.place(x = 300, y = 390)

        self.snowfall_1 = tk.Label(gui, 
                                bg = "#00008b",
                                fg = '#ffffff',
                                text = "Total Snowfall")
        self.snowfall_1.place(x = 450, y = 390)

        self.snowfall_2 = tk.Label(gui, 
                                bg = '#00008b',
                                fg = '#ffffff',
                                text = "Total Snowfall")
        self.snowfall_2.place(x = 600, y = 390)

        self.snowfall_3 = tk.Label(gui, 
                                bg = '#00008b',
                                fg = '#ffffff',
                                text = "Total Snowfall")
        self.snowfall_3.place(x = 750, y = 390)

        self.wind_speed_0 = tk.Label(gui, 
                                  bg = '#00008b',
                                  fg = '#ffffff',
                                  text = "Average Wind Speed")
        self.wind_speed_0.place(x = 300, y = 420)

        self.wind_speed_1 = tk.Label(gui, 
                                  bg = '#00008b',
                                  fg = '#ffffff',
                                  text = "Average Wind Speed")
        self.wind_speed_1.place(x = 450, y = 420)

        self.wind_speed_2 = tk.Label(gui, 
                                  bg = '#00008b',
                                  fg = '#ffffff',
                                  text = "Average Wind Speed")
        self.wind_speed_2.place(x = 600, y = 420)

        self.wind_speed_3 = tk.Label(gui, 
                                  bg = '#00008b',
                                  fg = '#ffffff',
                                  text = "Average Wind Speed")
        self.wind_speed_3.place(x = 750, y = 420)

        self.wind_direction_0 = tk.Label(gui, 
                                      bg = '#00008b',
                                      fg = '#ffffff',
                                      text = "Average Wind Direction")
        self.wind_direction_0.place(x = 300, y = 450)

        self.wind_direction_1 = tk.Label(gui, 
                                      bg = '#00008b',
                                      fg = '#ffffff',
                                      text = "Average Wind Direction")
        self.wind_direction_1.place(x = 450, y = 450)

        self.wind_direction_2 = tk.Label(gui, 
                                      bg = '#00008b',
                                      fg = '#ffffff',
                                      text = "Average Wind Direction")
        self.wind_direction_2.place(x = 600, y = 450)

        self.wind_direction_3 = tk.Label(gui, 
                                      bg = '#00008b',
                                      fg = '#ffffff',
                                      text = "Average Wind Direction")
        self.wind_direction_3.place(x = 750, y = 450)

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
        latitude = self.latitude_value.get()
        longitude = self.longitude_value.get()

        try:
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

                self.temperature_0.configure(text = f'{daily_temperature_2m_mean[0]} °F')
                self.rainfall_0.configure(text = f'{daily_rain_sum[0]} in')
                self.snowfall_0.configure(text = f'{daily_snowfall_sum[0]} in')
                self.wind_speed_0.configure(text = f'{daily_wind_speed_10m_mean[0]} mph')
                self.wind_direction_0.configure(text = f'{daily_wind_direction_10m_dominant[0]} °')

                self.temperature_1.configure(text = f'{daily_temperature_2m_mean[1]} °F')
                self.rainfall_1.configure(text = f'{daily_rain_sum[1]} in')
                self.snowfall_1.configure(text = f'{daily_snowfall_sum[1]} in')
                self.wind_speed_1.configure(text = f'{daily_wind_speed_10m_mean[1]} mph')
                self.wind_direction_1.configure(text = f'{daily_wind_direction_10m_dominant[1]} °')

                self.temperature_2.configure(text = f'{daily_temperature_2m_mean[2]} °F')
                self.rainfall_2.configure(text = f'{daily_rain_sum[2]} in')
                self.snowfall_2.configure(text = f'{daily_snowfall_sum[3]} in')
                self.wind_speed_2.configure(text = f'{daily_wind_speed_10m_mean[2]} mph')
                self.wind_direction_2.configure(text = f'{daily_wind_direction_10m_dominant[2]} °')

                self.temperature_3.configure(text = f'{daily_temperature_2m_mean[3]} °F')
                self.rainfall_3.configure(text = f'{daily_rain_sum[3]} in')
                self.snowfall_3.configure(text = f'{daily_snowfall_sum[3]} in')
                self.wind_speed_3.configure(text = f'{daily_wind_speed_10m_mean[3]} mph')
                self.wind_direction_3.configure(text = f'{daily_wind_direction_10m_dominant[3]} °')
            else:
                raise ValueError
            
        except ValueError:
            self.error.place(x = 500, y = 180)

        except TypeError:
            self.error.place(x = 500, y = 180)

        else:
            self.error.place_forget()