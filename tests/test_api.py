from tests.conftest import HEADERS

SAMPLE = {'title': 'Поставка оборудования', 'amount': 250000, 'stage': 'proposal', 'probability': 60, 'expected_close': '2026-03-01', 'notes': None}
BAD = {'title': 'x', 'amount': -5, 'stage': 'zzz', 'probability': 150, 'expected_close': 'не дата'}
UPDATED = {'title': 'Поставка оборудования v2', 'amount': 300000, 'stage': 'negotiation', 'probability': 80, 'expected_close': '2026-04-01', 'notes': 'скидка 5%'}
CHILD = {'kind': 'call', 'note': 'Созвон с клиентом'}


def make(client, parent_id, **over):
    body = {**SAMPLE, **over, "parent_id": parent_id}
    r = client.post("/deals", json=body, headers=HEADERS)
    assert r.status_code == 201, r.text
    return r.json()


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_create_and_read(client, parent_id):
    item = make(client, parent_id)
    assert item["id"] == 1
    assert client.get(f"/deals/{item['id']}").json()["parent_id"] == parent_id
    assert len(client.get("/deals").json()) == 1


def test_update(client, parent_id):
    item = make(client, parent_id)
    r = client.put(f"/deals/{item['id']}", json={**UPDATED, "parent_id": parent_id}, headers=HEADERS)
    assert r.status_code == 200
    for key, value in UPDATED.items():
        assert r.json()[key] == value


def test_delete(client, parent_id):
    item = make(client, parent_id)
    assert client.delete(f"/deals/{item['id']}", headers=HEADERS).status_code == 204
    assert client.get(f"/deals/{item['id']}").status_code == 404


def test_not_found(client, parent_id):
    assert client.get("/deals/999").status_code == 404
    assert client.put("/deals/999", json={**SAMPLE, "parent_id": parent_id}, headers=HEADERS).status_code == 404
    assert client.delete("/deals/999", headers=HEADERS).status_code == 404


def test_invalid_data(client, parent_id):
    r = client.post("/deals", json={**BAD, "parent_id": parent_id}, headers=HEADERS)
    assert r.status_code == 422


def test_unknown_parent(client):
    r = client.post("/deals", json={**SAMPLE, "parent_id": 12345}, headers=HEADERS)
    assert r.status_code == 422


def test_unknown_parent_on_update(client, parent_id):
    item = make(client, parent_id)
    r = client.put(f"/deals/{item['id']}", json={**SAMPLE, "parent_id": 777}, headers=HEADERS)
    assert r.status_code == 422


def test_requires_api_key(client, parent_id):
    assert client.post("/deals", json={**SAMPLE, "parent_id": parent_id}).status_code == 401
    assert client.post("/deals", json={**SAMPLE, "parent_id": parent_id},
                       headers={"X-API-Key": "wrong"}).status_code == 401


def test_duplicate_parent(client, parent_id):
    r = client.post("/clients", json={"name": "Основной"}, headers=HEADERS)
    assert r.status_code == 409
    assert len(client.get("/clients").json()) == 1


def test_pagination(client, parent_id):
    for _ in range(3):
        make(client, parent_id)
    assert len(client.get("/deals?limit=2").json()) == 2
    assert len(client.get("/deals?limit=2&offset=2").json()) == 1
    assert client.get("/deals?limit=0").status_code == 422


def test_children(client, parent_id):
    item = make(client, parent_id)
    r = client.post(f"/deals/{item['id']}/activities", json=CHILD, headers=HEADERS)
    assert r.status_code == 201
    assert len(client.get(f"/deals/{item['id']}/activities").json()) == 1
    assert client.post("/deals/999/activities", json=CHILD, headers=HEADERS).status_code == 404
    client.delete(f"/deals/{item['id']}", headers=HEADERS)
    assert client.get(f"/deals/{item['id']}/activities").status_code == 404


def test_report(client, parent_id):
    item = make(client, parent_id)
    client.post(f"/deals/{item['id']}/activities", json=CHILD, headers=HEADERS)
    r = client.get("/reports/top")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
