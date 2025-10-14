####################################
### NREL API example
####################################
### https://developer.nrel.gov/docs/
####################################
# This example shall receive data from NREL API
# Display it with Plotly and/or Seaborn
# Store the data in a CSV file
"""
Date: 2024-06-20
"""

import os
import requests

# Get api key from .env file
NREL_API_KEY = os.getenv("NREL_API_KEY")
if NREL_API_KEY is None:
    raise ValueError("NREL_API_KEY not found in environment variables. \
                     Please set it in the .env file.")


# Request functions
def get_solar_data(lat:int, lon:int, response_format:str="json", api_key:str=NREL_API_KEY):
    """Get solar data from NREL API

    Args:
        lat (int): Latitude of the location
        lon (int): Longitude of the location
        response_format (str, optional): Response format. Defaults to "json".
        api_key (str, optional): NREL API key. Defaults to NREL_API_KEY.
    Returns:
        dict: Response from NREL API
    """
    url = "https://developer.nrel.gov/api/solar/solar_resource/v1.json"
    params = {
        "api_key": api_key,
        "lat": lat,
        "lon": lon,
        "format": response_format
    }
    response = requests.get(url, params=params, timeout=5)
    if response.status_code == 200:
        return response.json()  # Return the JSON response as a dictionary
    else:
        response.raise_for_status()  # Raise an error for bad responses




def main():
    """Main function to demonstrate the NREL API request"""
    # Cordinates for Denver, CO
    latitude = 39.7392
    longitude = -104.9903

    solar_data = get_solar_data(latitude, longitude)
    print(solar_data)  # Print the received data

    # Data processing and visualization
    # (To be implemented: e.g., using pandas, plotly, seaborn)
    # Data storage
    # (To be implemented: e.g., saving to CSV using pandas)

# Usage
if __name__ == "__main__":
    main()
