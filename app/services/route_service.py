from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data" / "raw"

ROUTES_FILE = DATA_DIR / "routes.csv"
STOPS_FILE = DATA_DIR / "stops.csv"


def get_routes():
    """Return all available sample routes."""
    return pd.read_csv(ROUTES_FILE).fillna("")


def get_stops():
    """Return all available sample bus stops."""
    return pd.read_csv(STOPS_FILE).fillna("")


def search_routes(keyword):
    """Search routes by route ID, name, start or end stop."""
    routes = get_routes()

    keyword = keyword.strip().lower()

    if not keyword:
        return routes

    mask = routes.astype(str).apply(
        lambda column: column.str.lower().str.contains(
            keyword, regex=False
        )
    ).any(axis=1)

    return routes[mask]


def get_stops_for_route(route_id):
    """Return stops belonging to a particular route."""
    stops = get_stops()

    result = stops[
        stops["route_id"].str.upper() == route_id.strip().upper()
    ]

    return result.sort_values("stop_sequence")


def search_stops(keyword):
    """Search bus stops by name."""
    stops = get_stops()

    keyword = keyword.strip().lower()

    if not keyword:
        return stops

    return stops[
        stops["stop_name"].str.lower().str.contains(
            keyword, regex=False
        )
    ]
