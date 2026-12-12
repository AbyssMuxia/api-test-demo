# conftest.py 开头
from config.setting import BASE_URL
import pytest
import requests

@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    s.base_url = BASE_URL  # 这里用导入的变量
    yield s
    s.close()