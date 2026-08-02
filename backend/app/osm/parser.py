"""
=========================================
Module: parser.py

Purpose:
Parse and summarize Overpass API responses.

Author:
Sudhanva
=========================================
"""


def summarize(data: dict) -> dict:
    """
    Summarize an Overpass API response.
    """

    summary = {
        "total_elements": 0,
        "total_nodes": 0,
        "total_ways": 0,
        "total_relations": 0,
    }

    elements = data.get("elements", [])

    summary["total_elements"] = len(elements)

    for element in elements:

        if element["type"] == "node":
            summary["total_nodes"] += 1

        elif element["type"] == "way":
            summary["total_ways"] += 1

        elif element["type"] == "relation":
            summary["total_relations"] += 1

    return summary