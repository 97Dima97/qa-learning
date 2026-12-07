import pytest
import os
from dotenv import load_dotenv
from task_2_api import fetch_user_profile

def test_fetch_profile_success(valid_token):
    result = fetch_user_profile(valid_token)
    assert result["status"] == 200
    assert result["access"] == "granted"

@pytest.mark.parametrize("bad_login", ["", "admin!", "123", None])
def test_fetch_profile_invalid_token(bad_login):
    with pytest.raises(PermissionError):
        fetch_user_profile(bad_login)

