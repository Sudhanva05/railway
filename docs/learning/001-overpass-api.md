# Overpass API

## What I learned today

- OpenStreetMap stores data as Nodes, Ways and Relations.
- Overpass API is a query engine for OpenStreetMap.
- Overpass QL is used to retrieve specific GIS features.
- Railway tracks are stored as Ways.
- Ways reference Nodes instead of storing coordinates.
- Bounding boxes are ordered as South, West, North, East.
- Our application can now retrieve live railway data.

## Engineering Notes

- Keep query building separate from query execution.
- One module should have one responsibility.
- Verify queries in Overpass Turbo before debugging Python.