from tests.conftest import HEADERS
from tests.test_api import CHILD, make


def test_business_endpoint(client, parent_id):
    item = make(client, parent_id)
    client.post(f"/deals/{item['id']}/activities", json=CHILD, headers=HEADERS)
    path = "/deals/forecast/total".replace("{id}", str(item["id"]))
    r = client.get(path)
    assert r.status_code == 200, r.text
    assert client.get("/deals/forecast/total").status_code in (404, 200)
