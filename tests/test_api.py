from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_get_all_routes():
    response = client.get("/routes")
    assert response.status_code == 200
    assert response.json()["count"] == 6


def test_search_route():
    response = client.get("/routes", params={"keyword": "Central"})
    assert response.status_code == 200
    assert response.json()["count"] >= 1


def test_get_all_stops():
    response = client.get("/stops")
    assert response.status_code == 200
    assert response.json()["count"] > 0


def test_search_stop():
    response = client.get("/stops", params={"keyword": "Majestic"})
    assert response.status_code == 200
    assert response.json()["count"] >= 1


def test_get_route_stops():
    response = client.get("/routes/TP-001/stops")
    assert response.status_code == 200
    assert response.json()["count"] == 5


def test_invalid_route():
    response = client.get("/routes/TP-999/stops")
    assert response.status_code == 404


def test_journey_planning():
    response = client.get(
        "/journeys",
        params={
            "start": "Majestic",
            "destination": "Indiranagar"
        }
    )
    assert response.status_code == 200
    assert response.json()["count"] >= 1


def test_same_start_and_destination():
    response = client.get(
        "/journeys",
        params={
            "start": "Majestic",
            "destination": "Majestic"
        }
    )
    assert response.status_code == 200
    assert response.json()["count"] == 0


def test_demand_prediction():
    response = client.get(
        "/demand/predict",
        params={
            "route_id": "TP-001",
            "hour": 8,
            "is_weekend": False
        }
    )
    assert response.status_code == 200

    result = response.json()

    assert result["route_id"] == "TP-001"
    assert result["predicted_passengers"] >= 0
    assert result["demand_level"] in ["Low", "Moderate", "High"]
