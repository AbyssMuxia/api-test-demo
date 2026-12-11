#全局fixture
import pytest
import requests


@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    s.base_url = "https://jsonplaceholder.typicode.com"
    yield s
    s.close()