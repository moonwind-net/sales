#!/usr/bin/env python3
import os
import subprocess
import time
import requests
import json

# 启动服务
print("=" * 60)
print("启动 Docker 服务...")
print("=" * 60)
os.chdir("d:\\WSL2\\AI\\project")
result = subprocess.run(["docker-compose", "up", "--build", "-d"], capture_output=True, text=True)
print(result.stdout)
if result.stderr:
    print("STDERR:", result.stderr)

# 等待服务启动
print("\n等待服务启动中... (30秒)")
time.sleep(30)

# 检查服务状态
print("\n检查容器状态...")
result = subprocess.run(["docker-compose", "ps"], capture_output=True, text=True)
print(result.stdout)

# 获取后端日志
print("\n后端日志:")
result = subprocess.run(["docker-compose", "logs", "backend", "--tail", "30"], capture_output=True, text=True)
print(result.stdout)

# 测试 API
print("\n" + "=" * 60)
print("测试 API 功能")
print("=" * 60)

BASE_URL = "http://localhost:5000/api"
TEST_USER = "test@example.com"
TEST_PASSWORD = "test"
ADMIN_USER = "admin@example.com"
ADMIN_PASSWORD = "admin"

def log_response(label, response):
    print(f"\n{label}")
    print(f"状态码: {response.status_code}")
    try:
        print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except:
        print(f"响应: {response.text}")

# 1. 测试用户登录
print("\n1. 测试用户登录...")
try:
    resp = requests.post(f"{BASE_URL}/auth/login", json={
        "email": TEST_USER,
        "password": TEST_PASSWORD
    })
    log_response("用户登录结果:", resp)
    if resp.status_code == 200:
        test_token = resp.json()['data']['access_token']
        print(f"✓ 获得测试用户 token")
    else:
        print("✗ 用户登录失败")
        test_token = None
except Exception as e:
    print(f"✗ 登录异常: {e}")
    test_token = None

# 2. 测试管理员登录
print("\n2. 测试管理员登录...")
try:
    resp = requests.post(f"{BASE_URL}/auth/login", json={
        "email": ADMIN_USER,
        "password": ADMIN_PASSWORD
    })
    log_response("管理员登录结果:", resp)
    if resp.status_code == 200:
        admin_token = resp.json()['data']['access_token']
        print(f"✓ 获得管理员 token")
    else:
        print("✗ 管理员登录失败")
        admin_token = None
except Exception as e:
    print(f"✗ 管理员登录异常: {e}")
    admin_token = None

# 3. 获取商品列表
print("\n3. 获取商品列表...")
try:
    resp = requests.get(f"{BASE_URL}/products")
    log_response("商品列表:", resp)
    if resp.status_code == 200:
        products_count = len(resp.json()['data']['products'])
        print(f"✓ 获得 {products_count} 个商品")
except Exception as e:
    print(f"✗ 获取商品异常: {e}")

# 4. 获取分类列表
print("\n4. 获取分类列表...")
try:
    resp = requests.get(f"{BASE_URL}/products/categories")
    log_response("分类列表:", resp)
    if resp.status_code == 200:
        categories_count = len(resp.json()['data']['categories'])
        print(f"✓ 获得 {categories_count} 个分类")
except Exception as e:
    print(f"✗ 获取分类异常: {e}")

# 5. 获取管理员商品列表
if admin_token:
    print("\n5. 获取管理员商品列表...")
    try:
        resp = requests.get(
            f"{BASE_URL}/products/admin",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        log_response("管理员商品列表:", resp)
        if resp.status_code == 200:
            admin_products_count = len(resp.json()['data']['products'])
            print(f"✓ 获得 {admin_products_count} 个商品 (管理员视图)")
    except Exception as e:
        print(f"✗ 获取管理员商品异常: {e}")

# 6. 测试购物车
if test_token:
    print("\n6. 测试购物车...")
    try:
        resp = requests.post(
            f"{BASE_URL}/cart/add",
            headers={"Authorization": f"Bearer {test_token}"},
            json={"product_id": 1, "quantity": 2}
        )
        log_response("加入购物车:", resp)
        if resp.status_code == 200:
            print(f"✓ 成功加入购物车")
    except Exception as e:
        print(f"✗ 购物车异常: {e}")

print("\n" + "=" * 60)
print("测试完成！")
print("=" * 60)
