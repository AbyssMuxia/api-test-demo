#异常路径
def test_get_not(api):
    #请求一个不存在的ID看是否返回404
    r = api.get(f"{api.base_url}/posts/99999")
    assert r.status_code == 404
