from fastapi import FastAPI, HTTPException, Query

from app.services.route_service import (
    search_routes,
    search_stops,
    get_stops_for_route,
)
from app.services.journey_service import find_journeys
from app.services.demand_service import predict_demand

app = FastAPI(
    title="TransitPulse API",
    description="Bengaluru public transport assistant using sample data and ML.",
    version="1.3.0",
)

@app.get("/")
def home():
    return {
        "message": "Welcome to TransitPulse API",
        "status": "running",
        "data_type": "sample data"
    }

@app.get("/routes")
def routes(keyword: str = Query(default="")):
    result = search_routes(keyword)
    return {"count": len(result), "routes": result.to_dict(orient="records")}

@app.get("/stops")
def stops(keyword: str = Query(default="")):
    result = search_stops(keyword)
    return {"count": len(result), "stops": result.to_dict(orient="records")}

@app.get("/routes/{route_id}/stops")
def route_stops(route_id: str):
    result = get_stops_for_route(route_id)
    if result.empty:
        raise HTTPException(status_code=404, detail="Route not found or no stops available")
    return {
        "route_id": route_id.upper(),
        "count": len(result),
        "stops": result.to_dict(orient="records")
    }

@app.get("/journeys")
def journeys(
    start: str = Query(..., description="Starting bus stop"),
    destination: str = Query(..., description="Destination bus stop")
):
    result = find_journeys(start, destination)
    return {"count": len(result), "journeys": result, "data_source": "Sample data"}

@app.get("/demand/predict")
def demand_prediction(
    route_id: str = Query(..., pattern=r"^TP-00[1-6]$"),
    hour: int = Query(..., ge=0, le=23),
    is_weekend: bool = Query(default=False)
):
    try:
        return predict_demand(route_id, hour, is_weekend)
    except (ValueError, FileNotFoundError) as error:
        raise HTTPException(status_code=400, detail=str(error))
