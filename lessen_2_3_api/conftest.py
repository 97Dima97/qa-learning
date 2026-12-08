import pytest
import os
from dotenv import load_dotenv

@pytest.fixture
def valid_token():
    load_dotenv()
    return os.getenv("SECRET_KEY")

@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"

