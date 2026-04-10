#!/usr/bin/env python3
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:5000/api"
ADMIN_EMAIL = "admin@example.com"
ADMIN_PASSWORD = "admin"
USER_EMAIL = "test@example.com"
USER_PASSWORD = "test"

def log_test(title, success, details=""):
    status = "✓ PASS" if success else "✗ FAIL"
    print(f"\n{status} | {title}")
    if details:
        print(f"  {details}")

def log_response(response_data, show_full=False):
    try:
        if show_full:
            print(json.dumps(response_data, indent=2, ensure_ascii=False))
        else:
            if isinstance(response_data, dict):
                if 'success' in response_data:
                    print(f"  Success: {response_data['success']}")
                if 'message' in response_data:
                    print(f"  Message: {response_data['message']}")
                if 'error' in response_data:
                    print(f"  Error: {response_data['error']}")
    except:
        pass

print("=" * 70)
print(f"e-Commerce 系统 API 集成测试")
print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 70)

# ========== 1. 测试管理员登录 ==========
print("\n【1. 认证系统测试】")
print("-" * 70)

try:
    response = requests.post(f"{BASE_URL}/auth/login", json={
        "email": ADMIN_EMAIL,
        "password": ADMIN_PASSWORD
    }, timeout=5)
    
    success = response.status_code == 200
    log_test("管理员登录", success, f"状态码: {response.status_code}")
    
    if success:
        data = response.json()
        admin_token = data['data']['access_token']
        admin_user = data['data']['user']
        print(f"  用户: {admin_user['email']}")
        print(f"  is_admin: {admin_user.get('is_admin', 'N/A')}")
        log_response(data['data'])
    else:
        admin_token = None
        print(f"  响应: {response.text[:200]}")
except Exception as e:
    log_test("管理员登录", False, str(e))
    admin_token = None

# 测试普通用户登录
try:
    response = requests.post(f"{BASE_URL}/auth/login", json={
        "email": USER_EMAIL,
        "password": USER_PASSWORD
    }, timeout=5)
    
    success = response.status_code == 200
    log_test("普通用户登录", success, f"状态码: {response.status_code}")
    
    if success:
        data = response.json()
        user_token = data['data']['access_token']
        user_info = data['data']['user']
        print(f"  用户: {user_info['email']}")
        print(f"  is_admin: {user_info.get('is_admin', 'N/A')}")
    else:
        user_token = None
except Exception as e:
    log_test("普通用户登录", False, str(e))
    user_token = None

# ========== 2. 商品功能测试 ==========
print("\n【2. 商品管理测试】")
print("-" * 70)

# 获取商品列表
try:
    response = requests.get(f"{BASE_URL}/products", timeout=5)
    success = response.status_code == 200
    log_test("获取商品列表", success, f"状态码: {response.status_code}")
    
    if success:
        data = response.json()
        products = data['data']['products']
        pagination = data['data']['pagination']
        print(f"  商品数: {len(products)}")
        print(f"  总数: {pagination['total_items']}")
        if products:
            print(f"  第一个商品: {products[0]['name']} (¥{products[0]['price']})")
except Exception as e:
    log_test("获取商品列表", False, str(e))

# 获取分类列表
try:
    response = requests.get(f"{BASE_URL}/products/categories", timeout=5)
    success = response.status_code == 200
    log_test("获取分类列表", success, f"状态码: {response.status_code}")
    
    if success:
        data = response.json()
        categories = data['data']['categories']
        print(f"  分类数: {len(categories)}")
        if categories:
            print(f"  分类: {', '.join([c['name'] for c in categories[:3]])}")
except Exception as e:
    log_test("获取分类列表", False, str(e))

# ========== 3. 管理员功能测试 ==========
print("\n【3. 管理员权限测试】")
print("-" * 70)

if admin_token:
    # 获取管理员商品列表
    try:
        response = requests.get(
            f"{BASE_URL}/products/admin",
            headers={"Authorization": f"Bearer {admin_token}"},
            timeout=5
        )
        success = response.status_code == 200
        log_test("获取管理员商品列表", success, f"状态码: {response.status_code}")
        
        if success:
            data = response.json()
            products = data['data']['products']
            print(f"  商品总数: {len(products)}")
    except Exception as e:
        log_test("获取管理员商品列表", False, str(e))
    
    # 创建新商品
    try:
        new_product = {
            "name": "测试商品 - " + datetime.now().strftime("%H%M%S"),
            "description": "这是一个测试商品",
            "price": 99.99,
            "category_id": 1,
            "stock": 50,
            "image_url": "https://via.placeholder.com/200"
        }
        
        response = requests.post(
            f"{BASE_URL}/products/admin",
            headers={"Authorization": f"Bearer {admin_token}"},
            json=new_product,
            timeout=5
        )
        success = response.status_code == 201
        log_test("创建新商品", success, f"状态码: {response.status_code}")
        
        if success:
            data = response.json()
            created_product = data['data']['product']
            print(f"  商品ID: {created_product['id']}")
            print(f"  商品名: {created_product['name']}")
            print(f"  价格: ¥{created_product['price']}")
        else:
            print(f"  错误: {response.text[:200]}")
    except Exception as e:
        log_test("创建新商品", False, str(e))
else:
    print("✗ 跳过管理员测试 (无有效 token)")

# ========== 4. 购物车功能测试 ==========
print("\n【4. 购物车功能测试】")
print("-" * 70)

if user_token:
    # 获取购物车
    try:
        response = requests.get(
            f"{BASE_URL}/cart",
            headers={"Authorization": f"Bearer {user_token}"},
            timeout=5
        )
        success = response.status_code == 200
        log_test("获取购物车", success, f"状态码: {response.status_code}")
        
        if success:
            data = response.json()
            items = data['data']['items']
            print(f"  购物车商品数: {len(items)}")
    except Exception as e:
        log_test("获取购物车", False, str(e))
    
    # 添加商品到购物车
    try:
        response = requests.post(
            f"{BASE_URL}/cart/add",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"product_id": 1, "quantity": 2},
            timeout=5
        )
        success = response.status_code == 200
        log_test("添加商品到购物车", success, f"状态码: {response.status_code}")
        
        if success:
            data = response.json()
            print(f"  消息: {data.get('message', 'N/A')}")
    except Exception as e:
        log_test("添加商品到购物车", False, str(e))
else:
    print("✗ 跳过购物车测试 (无有效 token)")

# ========== 5. 订单功能测试 ==========
print("\n【5. 订单功能测试】")
print("-" * 70)

if user_token:
    # 获取订单列表
    try:
        response = requests.get(
            f"{BASE_URL}/orders",
            headers={"Authorization": f"Bearer {user_token}"},
            timeout=5
        )
        success = response.status_code == 200
        log_test("获取订单列表", success, f"状态码: {response.status_code}")
        
        if success:
            data = response.json()
            orders = data['data']['orders']
            print(f"  历史订单数: {len(orders)}")
    except Exception as e:
        log_test("获取订单列表", False, str(e))
else:
    print("✗ 跳过订单测试 (无有效 token)")

print("\n" + "=" * 70)
print("测试完成!")
print("=" * 70)
