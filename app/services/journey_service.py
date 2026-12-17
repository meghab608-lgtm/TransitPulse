from app.services.route_service import get_routes, get_stops_for_route


def find_journeys(start_stop, end_stop):
    """Find direct journeys between two stops."""

    start_stop = start_stop.strip().lower()
    end_stop = end_stop.strip().lower()

    if not start_stop or not end_stop:
        return []

    if start_stop == end_stop:
        return []

    routes = get_routes()
    journeys = []

    for _, route in routes.iterrows():
        stops = get_stops_for_route(route["route_id"])

        start_matches = stops[
            stops["stop_name"].str.lower() == start_stop
        ]

        end_matches = stops[
            stops["stop_name"].str.lower() == end_stop
        ]

        if start_matches.empty or end_matches.empty:
            continue

        start_sequence = start_matches.iloc[0]["stop_sequence"]
        end_sequence = end_matches.iloc[0]["stop_sequence"]

        if start_sequence >= end_sequence:
            continue

        journey_stops = stops[
            (stops["stop_sequence"] >= start_sequence)
            & (stops["stop_sequence"] <= end_sequence)
        ]

        journeys.append({
            "route_id": route["route_id"],
            "route_name": route["route_name"],
            "start_stop": start_matches.iloc[0]["stop_name"],
            "end_stop": end_matches.iloc[0]["stop_name"],
            "number_of_stops": len(journey_stops) - 1,
            "stops": journey_stops["stop_name"].tolist(),
            "estimated_travel_time_minutes": (len(journey_stops) - 1) * 5,
            "data_source": "Sample data"
        })

    return journeys
