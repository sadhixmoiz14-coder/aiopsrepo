from app import app, calculate_total


def test_calculate_total():
    assert calculate_total(100, 10) == 110


def test_home_page():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200


def test_total_api():
    client = app.test_client()

    response = client.get("/total")

    assert response.json["total"] == 110
