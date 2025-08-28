#!/usr/bin/env python3
import requests
import socket
import json

def test_connection():
    print("🔍 开始网络连接诊断...")
    print("=" * 50)
    
    # 测试后端API服务
    print("1. 测试后端API服务 (localhost:8888)")
    try:
        response = requests.get("http://localhost:8888/api/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ 后端API正常")
            print(f"   📊 频道数量: {data.get('channels_count', 0)}")
            print(f"   🔌 插件数量: {data.get('plugin_count', 0)}")
        else:
            print(f"   ❌ 后端API响应异常: {response.status_code}")
    except Exception as e:
        print(f"   ❌ 后端API连接失败: {e}")
    
    print()
    
    # 测试前端服务
    print("2. 测试前端服务 (localhost:8081)")
    try:
        response = requests.get("http://localhost:8081/", timeout=5)
        if response.status_code == 200:
            print(f"   ✅ 前端服务正常")
        else:
            print(f"   ❌ 前端服务响应异常: {response.status_code}")
    except Exception as e:
        print(f"   ❌ 前端服务连接失败: {e}")
    
    print()
    
    # 测试前端代理API
    print("3. 测试前端代理API")
    try:
        response = requests.get("http://localhost:8081/api/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ 前端代理API正常")
            print(f"   📊 频道数量: {data.get('channels_count', 0)}")
        else:
            print(f"   ❌ 前端代理API响应异常: {response.status_code}")
    except Exception as e:
        print(f"   ❌ 前端代理API连接失败: {e}")
    
    print()
    
    # 测试搜索功能
    print("4. 测试搜索功能")
    try:
        response = requests.get("http://localhost:8081/api/search?kw=测试", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('code') == 0:
                total = data.get('data', {}).get('total', 0)
                print(f"   ✅ 搜索功能正常，找到 {total} 个结果")
            else:
                print(f"   ❌ 搜索功能异常: {data.get('message', '未知错误')}")
        else:
            print(f"   ❌ 搜索请求失败: {response.status_code}")
    except Exception as e:
        print(f"   ❌ 搜索功能连接失败: {e}")
    
    print()
    
    # 检查端口监听
    print("5. 检查端口监听状态")
    try:
        # 检查8888端口
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', 8888))
        if result == 0:
            print("   ✅ 端口 8888 正常监听")
        else:
            print("   ❌ 端口 8888 无法连接")
        sock.close()
        
        # 检查8081端口
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', 8081))
        if result == 0:
            print("   ✅ 端口 8081 正常监听")
        else:
            print("   ❌ 端口 8081 无法连接")
        sock.close()
    except Exception as e:
        print(f"   ❌ 端口检查失败: {e}")
    
    print()
    print("=" * 50)
    print("🏁 诊断完成")

if __name__ == "__main__":
    test_connection()
