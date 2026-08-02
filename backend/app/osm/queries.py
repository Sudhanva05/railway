# def railway_bbox_query(
#     south: float,
#     west: float,
#     north: float,
#     east: float,
# ) -> str:

#     return f"""
#     [out:json][timeout:25];

#     (
#       way["railway"="rail"]({south},{west},{north},{east});
#     );

#     out body;
#     >;
#     out skel qt;
#     """

"""
=========================================
Module: queries.py

Purpose:
Contains reusable Overpass QL query builders.

Author:
Sudhanva
=========================================
"""


def railway_bbox_query(
    south: float,
    west: float,
    north: float,
    east: float,
) -> str:
    """
    Build an Overpass query for railway ways
    inside a bounding box.
    """

    return f"""
[out:json][timeout:25];

(
  way["railway"="rail"]({south},{west},{north},{east});
);

out body;
>;
out skel qt;
"""