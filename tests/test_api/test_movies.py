def test_movies_genres_directors_endpoints(client):
    resp_all = client.get("/movies")
    assert resp_all.status_code == 200
    assert len(resp_all.json()) == 15

    resp_p1 = client.get("/movies?page=1&status=new")
    assert resp_p1.status_code == 200
    items = resp_p1.json()
    assert len(items) == 12
    assert items[0]["year"] >= items[-1]["year"]

    resp_search = client.get("/movies?query=Дюна")
    assert resp_search.status_code == 200
    assert len(resp_search.json()) == 2

    assert client.get("/movies/1").status_code == 200
    assert client.get("/movies/9999").status_code == 404
    assert len(client.get("/genres").json()) == 5
    assert len(client.get("/directors").json()) == 5


def test_favorites_flow(client):
    assert client.post("/favorites/movies/5").status_code == 401

    reg = client.post(
        "/auth/register",
        json={
            "email": "fav@example.com",
            "password": "password123",
            "first_name": "Ольга",
            "last_name": "Смирнова",
        },
    )
    token = reg.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    add_resp = client.post("/favorites/movies/5", headers=headers)
    assert add_resp.status_code == 201

    favs = client.get("/users/me/favorites", headers=headers)
    assert favs.status_code == 200
    assert [m["id"] for m in favs.json()] == [5]

    del_resp = client.delete("/favorites/movies/5", headers=headers)
    assert del_resp.status_code == 200

    favs_after = client.get("/users/me/favorites", headers=headers)
    assert favs_after.json() == []
