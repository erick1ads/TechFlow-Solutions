import pytest
from app import create_app

@pytest.fixture()
def client(tmp_path):
    db_path = tmp_path / "test.db"
    app = create_app({"TESTING": True, "DATABASE": str(db_path), "SECRET_KEY": "test"})
    with app.test_client() as client:
        yield client

def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Gerenciador de Tarefas" in response.data

def test_create_task(client):
    response = client.post("/tasks/new", data={
        "title": "Separar pedidos", "description": "Pedidos urgentes",
        "priority": "Alta"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert "Separar pedidos".encode() in response.data

def test_empty_title_is_rejected(client):
    response = client.post("/tasks/new", data={"title": "   "})
    assert response.status_code == 200
    assert "Informe um título".encode() in response.data

def test_edit_and_delete_task(client):
    client.post("/tasks/new", data={"title": "Conferir estoque"})
    with client.application.app_context():
        from models import get_db
        db = get_db(client.application.config["DATABASE"])
        task = db.execute("SELECT id FROM tasks").fetchone()
        task_id = task["id"]
    response = client.post(f"/tasks/{task_id}/edit", data={
        "title": "Conferir estoque atualizado", "priority": "Média",
        "status": "Em Progresso"
    }, follow_redirects=True)
    assert "Conferir estoque atualizado".encode() in response.data
    response = client.post(f"/tasks/{task_id}/delete", follow_redirects=True)
    assert "Conferir estoque atualizado".encode() not in response.data
