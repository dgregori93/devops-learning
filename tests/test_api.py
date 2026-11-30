import pandas as pd
import pytest

from fastapi.testclient import TestClient
from main import app, get_production_data
from pathlib import Path

client = TestClient(app)
TEST_DATA = Path(__file__).parent / "test_production_data.csv"
@pytest.fixture
def test_data():
    return pd.read_csv(TEST_DATA)


@pytest.fixture(autouse=True)
def override_production_data(test_data):

    app.dependency_overrides[get_production_data] = lambda: test_data

    yield

    app.dependency_overrides.clear()

def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Industrial Monitoring API is running!"
    }

def test_get_machines():
    response = client.get("/machines")

    assert response.status_code == 200

    data = response.json()

    assert len(data["machines"]) == 4
    assert data["machines"][0]["machine"] == "T001"
    assert data["machines"][0]["status"] == "OK"

def test_get_warnings():
    response = client.get("/warnings")

    assert response.status_code == 200

    data = response.json()

    assert data["warning_count"] == 1
    assert len(data["warnings"]) == 1

    assert data["warnings"][0]["machine"] == "T002"
    assert data["warnings"][0]["temperature"] == 95.0

def test_get_summary():
    response = client.get("/summary")

    assert response.status_code == 200

    data = response.json()

    assert data["total_machines"] == 4
    assert data["ok_machines"] == 2
    assert data["warning_machines"] == 1
    assert data["data_errors"] == 1

def test_temperature_threshold(monkeypatch):

    def get_boundary_test_data():
        return pd.DataFrame({
            "machine": ["B001", "B002"],
            "temperature": [85, 86],
            "pressure": [10.0, 10.0],
            "vibration": [2.0, 2.0]
        })

    monkeypatch.setitem(
        app.dependency_overrides,
        get_production_data,
        get_boundary_test_data
    )

    response = client.get("/machines")
    data = response.json()

    assert response.status_code == 200
    assert data["machines"][0]["status"] == "OK"
    assert data["machines"][1]["status"] == "WARNING"



def test_missing_temperature(monkeypatch):

    def get_missing_data():
        return pd.DataFrame({
            "machine": ["B001"],
            "temperature": [None],
            "pressure": [10.0],
            "vibration": [2.0]
        })

    monkeypatch.setitem(
	app.dependency_overrides,
	get_production_data,
	get_missing_data
    )

    response = client.get("/machines")
    data = response.json()

    assert response.status_code == 200
    assert data["machines"][0]["status"] == "DATA_ERROR"
    assert data["machines"][0]["temperature"] is None

def test_empty_production_data(monkeypatch):

    def get_empty_data():
        return pd.DataFrame(
            columns=[
                "machine",
                "temperature",
                "pressure",
                "vibration"
            ]
        )

    monkeypatch.setitem(
        app.dependency_overrides,
        get_production_data,
        get_empty_data
    )

    response = client.get("/summary")
    data = response.json()

    assert response.status_code == 200
    assert data["total_machines"] == 0
    assert data["ok_machines"] == 0
    assert data["warning_machines"] == 0
    assert data["data_errors"] == 0


def test_get_production_data():

    data = get_production_data()

    assert isinstance(data, pd.DataFrame)
    assert not data.empty

    assert list(data.columns) == [
        "machine",
        "temperature",
        "pressure",
        "vibration"
    ]

def test_get_pressure():
    response = client.get("/pressure")

    assert response.status_code == 200

    result = response.json()

    assert "machines" in result
    assert len(result["machines"]) == 4

    assert result["machines"][0]["pressure"] == 10.0
    assert result["machines"][0]["status"] == "OK"

    assert result["machines"][1]["pressure"] == 12.0
    assert result["machines"][1]["status"] == "OK"
