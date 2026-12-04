import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_get_single_post(api):
    response = api.get("/posts/1")
    assert response.status == 200
    body = response.json()
    assert body["id"] == 1
    assert {"userId", "id", "title", "body"} <= body.keys()


@pytest.mark.api
@pytest.mark.regression
def test_list_posts_returns_100(api):
    response = api.get("/posts")
    assert response.status == 200
    assert len(response.json()) == 100


@pytest.mark.api
@pytest.mark.regression
def test_create_post_returns_201(api):
    payload = {"title": "qa framework", "body": "created by a test", "userId": 1}
    response = api.post("/posts", data=payload)
    assert response.status == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert "id" in body


@pytest.mark.api
@pytest.mark.regression
def test_unknown_post_returns_404(api):
    response = api.get("/posts/999999")
    assert response.status == 404


@pytest.mark.api
@pytest.mark.regression
def test_comments_belong_to_requested_post(api):
    response = api.get("/posts/1/comments")
    assert response.status == 200
    comments = response.json()
    assert comments and all(c["postId"] == 1 for c in comments)
