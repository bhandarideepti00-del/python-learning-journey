
# ============================================================
# Module 5: Working with NumPy Arrays and Simple APIs
# File: 04_api_setup.py
# Topic: API Setup
# ============================================================

# Before running this file, install Requests:
#
# python -m pip install requests
#
# Requests allows Python programs to send HTTP requests.


# ------------------------------------------------------------
# 1. IMPORTING THE REQUESTS LIBRARY
# ------------------------------------------------------------

import requests

print("Requests Library Imported Successfully.")

# Display the installed Requests version.
print("Requests Version:", requests.__version__)


# ------------------------------------------------------------
# 2. CONFIGURING AN API ENDPOINT
# ------------------------------------------------------------

# An endpoint is the URL used to access an API resource.

base_url = "https://jsonplaceholder.typicode.com"

resource = "/posts"

api_url = base_url + resource

print("\nBase URL:", base_url)
print("Resource:", resource)
print("Complete Endpoint:", api_url)


# ------------------------------------------------------------
# 3. PREPARING REQUEST HEADERS
# ------------------------------------------------------------

# HTTP headers provide additional information about
# a request.
#
# Accept tells the server which response format is expected.

headers = {
    "Accept": "application/json"
}

print("\nRequest Headers:")
print(headers)


# ------------------------------------------------------------
# 4. PREPARING QUERY PARAMETERS
# ------------------------------------------------------------

# Parameters can be used to filter or customize requests.

parameters = {
    "userId": 1
}

print("\nQuery Parameters:")
print(parameters)


# ------------------------------------------------------------
# 5. SENDING A CONFIGURED REQUEST
# ------------------------------------------------------------

# requests.get() sends an HTTP GET request.
#
# timeout prevents the program from waiting indefinitely.

try:
    response = requests.get(
        api_url,
        headers=headers,
        params=parameters,
        timeout=10
    )

    response.raise_for_status()

    print("\nRequest Successful!")
    print("Status Code:", response.status_code)
    print("Final Request URL:", response.url)

    data = response.json()

    print("Number of Records Received:", len(data))

except requests.exceptions.Timeout:
    print("The API request timed out.")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.ConnectionError:
    print("Could not connect to the API.")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)


# ------------------------------------------------------------
# 6. API AUTHENTICATION CONCEPT
# ------------------------------------------------------------

# Some APIs require an API key or access token.
# Never hardcode real API keys in source code.
#
# They can be stored in environment variables instead.
#
# Example:
#
# import os
#
# api_key = os.getenv("MY_API_KEY")
#
# if api_key:
#     headers = {
#         "Authorization": f"Bearer {api_key}"
#     }
#
# Do not publish private API keys on GitHub.


# ------------------------------------------------------------
# 7. API SETUP SUMMARY
# ------------------------------------------------------------

print("\nAPI Setup Summary:")
print("1. Install the required library.")
print("2. Import the Requests library.")
print("3. Identify the API endpoint.")
print("4. Prepare headers and parameters.")
print("5. Send the HTTP request.")
print("6. Check the response.")
print("7. Process the returned JSON data.")
