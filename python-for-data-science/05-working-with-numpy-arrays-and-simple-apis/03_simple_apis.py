
# ============================================================
# Module 5: Working with NumPy Arrays and Simple APIs
# File: 03_simple_apis.py
# Topic: Simple APIs
# ============================================================

import requests


# ------------------------------------------------------------
# 1. UNDERSTANDING AN API
# ------------------------------------------------------------

# API stands for Application Programming Interface.
#
# It allows different software applications to communicate.
#
# An API endpoint is a URL through which we can request data.

api_url = "https://jsonplaceholder.typicode.com/posts"

print("API Endpoint:")
print(api_url)


# ------------------------------------------------------------
# 2. SENDING A GET REQUEST
# ------------------------------------------------------------

# GET is an HTTP method used to retrieve information
# from a server.

try:
    response = requests.get(api_url, timeout=10)

    print("\nHTTP Response Status:")
    print(response.status_code)

    # A successful GET request normally returns status 200.
    if response.status_code == 200:
        print("Request Successful!")
    else:
        print("Request Failed.")

except requests.exceptions.RequestException as error:
    print("Error connecting to API:", error)


# ------------------------------------------------------------
# 3. UNDERSTANDING RESPONSE STATUS CODES
# ------------------------------------------------------------

# Common HTTP status codes:
#
# 200 - OK: Request successful.
# 201 - Created: A resource was created.
# 400 - Bad Request: Invalid request.
# 401 - Unauthorized: Authentication required.
# 403 - Forbidden: Access denied.
# 404 - Not Found: Resource does not exist.
# 500 - Internal Server Error: Server-side error.


# ------------------------------------------------------------
# 4. READING JSON DATA
# ------------------------------------------------------------

# JSON stands for JavaScript Object Notation.
# APIs commonly use JSON to exchange structured data.

try:
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()

    # json() converts the JSON response into Python objects.
    posts = response.json()

    print("\nFirst API Record:")
    print(posts[0])

except requests.exceptions.RequestException as error:
    print("API Request Error:", error)


# ------------------------------------------------------------
# 5. EXTRACTING INFORMATION FROM JSON
# ------------------------------------------------------------

try:
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()

    posts = response.json()

    print("\nFirst Five Posts:")

    for post in posts[:5]:
        print("\nPost ID:", post["id"])
        print("User ID:", post["userId"])
        print("Title:", post["title"])

except requests.exceptions.RequestException as error:
    print("API Request Error:", error)


# ------------------------------------------------------------
# 6. REQUESTING A SPECIFIC RESOURCE
# ------------------------------------------------------------

# We can request a specific post by adding its ID
# to the endpoint URL.

post_id = 1

specific_post_url = (
    f"https://jsonplaceholder.typicode.com/posts/{post_id}"
)

try:
    response = requests.get(specific_post_url, timeout=10)
    response.raise_for_status()

    post = response.json()

    print("\nSpecific Post:")
    print("ID:", post["id"])
    print("Title:", post["title"])
    print("Body:", post["body"])

except requests.exceptions.RequestException as error:
    print("API Request Error:", error)


# ------------------------------------------------------------
# 7. USING QUERY PARAMETERS
# ------------------------------------------------------------

# Query parameters allow us to filter API requests.
# JSONPlaceholder supports filtering posts by userId.

parameters = {"userId": 1}

try:
    response = requests.get(
        api_url,
        params=parameters,
        timeout=10
    )

    response.raise_for_status()

    user_posts = response.json()

    print("\nPosts Belonging to User 1:")

    for post in user_posts:
        print(post["id"], "-", post["title"])

except requests.exceptions.RequestException as error:
    print("API Request Error:", error)
