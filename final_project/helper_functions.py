"""
Final Project Helper Functions - Tommy Bough

A file for various helper functions that may be needed.
"""

def compass(daily_wind_direction_10m_dominant):
    """
    Creates a function that helps translate wind direction degrees to an easier format to read.
    """
    if 0 <= daily_wind_direction_10m_dominant.flat and daily_wind_direction_10m_dominant.flat <= 22.5:
        return 'S'
    elif 22.5 < daily_wind_direction_10m_dominant.flat and daily_wind_direction_10m_dominant.flat <= 67.5:
        return 'SW'
    elif 67.5 < daily_wind_direction_10m_dominant.flat and daily_wind_direction_10m_dominant.flat <= 112.5:
        return 'W'
    elif 112.5 < daily_wind_direction_10m_dominant.flat and daily_wind_direction_10m_dominant.flat <= 157.5:
        return 'NW'
    elif 157.5 < daily_wind_direction_10m_dominant.flat and daily_wind_direction_10m_dominant.flat <= 202.5:
        return 'N'
    elif 202.5 < daily_wind_direction_10m_dominant.flat and daily_wind_direction_10m_dominant.flat <= 247.5:
        return 'NE'
    elif 247.5 < daily_wind_direction_10m_dominant.flat and daily_wind_direction_10m_dominant.flat <= 292.5:
        return 'E'
    elif 292.5 < daily_wind_direction_10m_dominant.flat and daily_wind_direction_10m_dominant.flat <= 337.5:
        return 'SE'
    elif 337.5 < daily_wind_direction_10m_dominant.flat:
        return 'S'