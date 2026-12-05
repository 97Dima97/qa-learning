import pytest
import os
from dotenv import load_dotenv
from task_2_api import fetch_user_profile


@pytest.fixture
def valid_token():
    load_dotenv()
    return os.getenv("SECRET_KEY")


def test_fetch_profile_success(valid_token):
    result = fetch_user_profile(valid_token)
    assert result["status"] == 200
    assert result["access"] == "granted"


def test_fetch_profile_invalid_token():
    with pytest.raises(PermissionError):
        fetch_user_profile("wrong_token")

