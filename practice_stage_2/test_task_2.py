import requests
import pytest


@pytest.mark.parametrize("comment_id", [0, -1, 99999, 'abc'])
def test_stability_comments(base_url, comment_id):
    get_comments = base_url + "/comments"
    response = requests.get(f"{get_comments}/{comment_id}",timeout=10)
    assert response.status_code == 404
    assert response.json() == {}
