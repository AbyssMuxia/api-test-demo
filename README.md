# 接口自动化测试框架 (pytest + requests)

## 项目简介
本项目是基于 `pytest` 和 `requests` 搭建的接口自动化测试练习框架，针对 jsonplaceholder 公开接口进行测试。

## 技术栈
- Python 3
- pytest
- requests
- pytest-html (测试报告)

## 框架结构
- `config/`: 存放基础配置（如 BASE_URL）
- `test/`: 测试用例目录
  - `conftest.py`: 全局 fixture，管理 Session 级别的请求会话
  - `test_smoke.py`: 冒烟测试用例
  - `test_post_h.py`: 正常路径用例，包含协议层/结构层/业务层三层断言
  - `test_post_e.py`: 异常路径用例，覆盖 404 错误场景
- `pytest.ini`: pytest 配置文件

## 如何运行
1. 安装依赖：`pip install -r requirements.txt` (如果没有 requirements 文件，可以先写 `pip install pytest requests pytest-html`)
2. 运行测试：`pytest`
3. 生成 HTML 报告：`pytest --html=report.html`
