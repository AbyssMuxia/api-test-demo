#正常路径
def test_get_url(api):
    post_id = 1
    #发请求
    r = api.get(f"{api.base_url}/posts/{post_id}")

    #第一层：协议层（判断状态码是不是200）
    assert r.status_code == 200

    data = r.json()

    #第二层:结构层(判断字段是否存在以及类型是否正确）
    assert isinstance(data, dict)
    assert isinstance(data.get("id"), int)
    assert isinstance(data.get("title"), str)
    assert isinstance(data.get("userId"), int)

    #业务层:（判断返回的数据是不是我想要的）
    assert data["id"] == post_id


def test_create_post(api):
    #准备发送的数据
    data = {
        "title": "学习 pytest",
        "body":  "这是一个test",
        "userId": 1
           }

    #使用api.post发送
    r = api.post(f"{api.base_url}/posts", json=data)

    #断言返回值是否是201
    assert r.status_code == 201

    #验证
    data2 = r.json()
    assert data2["title"] == "学习 pytest"
    assert "id" in data2