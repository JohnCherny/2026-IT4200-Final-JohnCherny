from app import find_by_id, total_stats


def test_bug_endpoint(client):
    response = client.get("/pokemon/bug")
    assert response.status_code == 200
    data = response.get_json()
    assert data["count"] == 8
    assert len(data["pokemon"]) == 8
    assert all("Bug" in p["types"] for p in data["pokemon"])


def test_bug_endpoint_matches_type_filter(client):
    bugs = client.get("/pokemon/bug").get_json()
    filtered = client.get("/pokemon?type=bug").get_json()
    assert bugs == filtered


def test_mixed_case_type_filter(client):
    data = client.get("/pokemon?type=PoIsOn").get_json()
    assert data["count"] == 9


def test_find_by_id():
    assert find_by_id(25)["name"] == "Pikachu"
    assert find_by_id(999999) is None


def test_total_stats():
    assert total_stats(find_by_id(25)) == 220
