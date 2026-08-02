# from fastapi import FastAPI

# from backend.app.osm.overpass import query_overpass
# from backend.app.osm.queries import railway_bbox_query


# app = FastAPI(
#     title="Railway Corridor Extractor",
#     version="0.1.0",
# )


# @app.get("/")
# def root():
#     return {
#         "message": "Railway Corridor Extractor API"
#     }


# @app.get("/health")
# def health():
#     return {
#         "status": "healthy",
#         "service": "Railway Corridor Extractor",
#     }


# @app.get("/test-overpass")
# def test_overpass():

#     query = """
#     [out:json];
#     node(50.746,7.154,50.748,7.157);
#     out;
#     """

#     try:

#         data = query_overpass(query)

#         return {
#             "status": "success",
#             "elements_returned": len(data.get("elements", [])),
#         }

#     except Exception as e:

#         return {
#             "status": "error",
#             "message": str(e),
#         }


# @app.get("/railway-test")
# def railway_test():

#     query = railway_bbox_query(
#         south=23.45,
#         west=86.62,
#         north=23.54,
#         east=86.73,
#     )

#     try:
#         data = query_overpass(query)
#         return data
      
#     except Exception as e:
#         return {
#             "status": "error",
#             "message": str(e),
#         }

from fastapi import FastAPI

from backend.app.osm.overpass import query_overpass
from backend.app.osm.queries import railway_bbox_query
from backend.app.osm.parser import summarize

app = FastAPI(
    title="Railway Corridor Extractor",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Railway Corridor Extractor API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "Railway Corridor Extractor",
    }


@app.get("/railway-test")
def railway_test():

    query = railway_bbox_query(
        south=23.45,
        west=86.62,
        north=23.54,
        east=86.73,
    )

    try:

        data = query_overpass(query)

        summary = summarize(data)

        return {
            "status": "success",
            "summary": summary
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e),
        }