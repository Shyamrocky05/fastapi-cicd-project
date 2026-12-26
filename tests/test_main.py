from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Student Management API"
    }


def test_get_all_students():
    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json()) == 3


def test_get_student_by_id():
    response = client.get("/students/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Shyam",
        "course": "Python",
    }


def test_student_not_found():
    response = client.get("/students/100")

    assert response.status_code == 404
    assert response.json() == {"detail": "Student not found"}
