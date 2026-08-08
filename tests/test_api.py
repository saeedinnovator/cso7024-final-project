import json
from urllib.request import urlopen
from urllib.error import HTTPError

BASE_URL = "http://localhost:8000"


def test_root_endpoint():
    with urlopen(f"{BASE_URL}/") as response:
        assert response.status == 200

        data = json.loads(response.read().decode("utf-8"))

        assert data["service"] == "Northwind Logistics delivery tracking"
        assert "/health" in data["endpoints"]
        assert "/deliveries" in data["endpoints"]


def test_health_endpoint():
    with urlopen(f"{BASE_URL}/health") as response:
        assert response.status == 200

        data = json.loads(response.read().decode("utf-8"))

        assert data == {"status": "ok"}


def test_get_all_deliveries():
    with urlopen(f"{BASE_URL}/deliveries") as response:
        assert response.status == 200

        deliveries = json.loads(response.read().decode("utf-8"))

        assert isinstance(deliveries, list)
        assert len(deliveries) > 0


def test_get_specific_delivery():
    with urlopen(f"{BASE_URL}/deliveries/NL-1002") as response:
        assert response.status == 200

        delivery = json.loads(response.read().decode("utf-8"))

        assert delivery["id"] == "NL-1002"
        assert delivery["destination"] == "Bristol"
        assert delivery["status"] == "delivered"


def test_unknown_delivery_returns_404():
    try:
        urlopen(f"{BASE_URL}/deliveries/NL-9999")
        assert False, "Expected HTTP 404"
    except HTTPError as error:
        assert error.code == 404

        payload = json.loads(error.read().decode("utf-8"))

        assert "error" in payload


def test_unknown_endpoint_returns_404():
    try:
        urlopen(f"{BASE_URL}/invalid-endpoint")
        assert False, "Expected HTTP 404"
    except HTTPError as error:
        assert error.code == 404

        payload = json.loads(error.read().decode("utf-8"))

        assert payload["error"] == "Not found"