#冒烟测试
import requests

def test_smoke(api):
    r = api.get(f"{api.base_url}/posts/1")
    assert r.status_code == 200