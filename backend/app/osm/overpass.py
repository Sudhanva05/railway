# """
# =========================================
# Module: overpass.py

# Purpose:
# Handles communication with the
# OpenStreetMap Overpass API.

# Author:
# Sudhanva
# =========================================
# """

# import requests

# OVERPASS_URL = "https://overpass-api.de/api/interpreter"
# HEADERS = {
#     "User-Agent": "RailwayCorridorExtractor/0.1 (contact: local-dev)",
# }


# def query_overpass(query: str) -> dict:
#     """
#     Execute an Overpass QL query.
#     """

#     response = requests.post(
#         OVERPASS_URL,
#         data={"data": query},
#         headers=HEADERS,
#         timeout=60,
#     )

#     response.raise_for_status()

#     return response.json()


"""
=========================================
Module: overpass.py

Purpose:
Handles communication with the
OpenStreetMap Overpass API.

Author:
Sudhanva
=========================================
"""

import requests

OVERPASS_URL = "https://overpass-api.de/api/interpreter"

HEADERS = {
    "User-Agent": "RailwayCorridorExtractor/0.1 (local development)",
}


def query_overpass(query: str) -> dict:
    """
    Execute an Overpass QL query and return
    the parsed JSON response.
    """

    print("\n========== OVERPASS QUERY ==========")
    print("====================================\n")

    response = requests.post(
        OVERPASS_URL,
        data={"data": query},
        headers=HEADERS,
        timeout=60,
    )

    print(f"Status Code : {response.status_code}")
    print(f"Content-Type: {response.headers.get('Content-Type')}")
    print("\n========== RESPONSE (First 500 chars) ==========")
    print(response.text[:500])
    print("================================================\n")

    response.raise_for_status()

    return response.json()