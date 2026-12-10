
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import json

from main import app, API_KEY
from database import Base, get_db


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestSession = sessionmaker(bind=engine)

Base.metadata.create_all(bind=engine)


def get_test_db():
    db = TestSession()

    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = get_test_db

client = TestClient(app)

headers = {"x-api-key": API_KEY}

with open("testdata.json") as file:
    testdata = json.load(file)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_create_map():
    response = client.post(
        "/maps", json=testdata, headers=headers
    )
    assert response.status_code == 201


def test_get_maps():
    client.post("/maps", json=testdata, headers=headers)

    response = client.get("/maps")

    assert response.status_code == 200
    assert len(response.json()) > 0

    for karte in response.json():
        assert "data" not in karte


def test_get_map():
    created = client.post(
        "/maps", json=testdata, headers=headers
    )

    id = created.json()["id"]

    response = client.get(f"/maps/{id}")

    assert response.status_code == 200
    assert response.json()["data"] == testdata["data"]


def test_map_not_found():
    response = client.get("/maps/999999")
    assert response.status_code == 404


def test_invalid_data():
    invalid_data = testdata.copy()
    invalid_data["width"] = 10

    response = client.post(
        "/maps", json=invalid_data, headers=headers
    )

    assert response.status_code == 422


def test_without_api_key():
    response = client.post("/maps", json=testdata)
    assert response.status_code == 401


def test_delete_map():
    created = client.post(
        "/maps", json=testdata, headers=headers
    )

    id = created.json()["id"]

    response = client.delete(
        f"/maps/{id}", headers=headers
    )

    assert response.status_code == 204
    assert client.get(f"/maps/{id}").status_code == 404


def test_delete_without_api_key():
    response = client.delete("/maps/1")
    assert response.status_code == 401
