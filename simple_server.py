#!/usr/bin/env python3
import http.server
import socketserver
import urllib.parse
import json
import os
import requests

PORT = 8081
API_BASE_URL = "http://localhost:8888"

class PanSouHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # 处理根路径，返回HTML页面
        if self.path == '/' or self.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # 读取HTML文件
            with open('index.html', 'r', encoding='utf-8') as f:
                html_content = f.read()
            self.wfile.write(html_content.encode('utf-8'))
            return
        
        # 代理API请求到后端服务
        if self.path.startswith('/api/'):
            try:
                # 构建API URL
                api_url = f"{API_BASE_URL}{self.path}"
                
                # 使用requests库发送请求
                response = requests.get(api_url, headers={
                    'User-Agent': 'PanSou-Proxy/1.0'
                }, timeout=30)
                
                # 设置响应头
                self.send_response(response.status_code)
                self.send_header('Content-type', response.headers.get('Content-Type', 'application/json'))
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type')
                self.end_headers()
                
                # 返回响应内容
                self.wfile.write(response.content)
                return
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                error_response = json.dumps({
                    'error': 'API request failed',
                    'message': str(e)
                })
                self.wfile.write(error_response.encode('utf-8'))
                return
        
        # 处理其他静态文件
        try:
            return super().do_GET()
        except Exception as e:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(f"File not found: {self.path}".encode('utf-8'))
    
    def do_OPTIONS(self):
        # 处理CORS预检请求
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def do_POST(self):
        # 代理POST请求到后端API
        if self.path.startswith('/api/'):
            try:
                # 读取请求体
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length)
                
                # 构建API URL
                api_url = f"{API_BASE_URL}{self.path}"
                
                # 使用requests库发送POST请求
                response = requests.post(api_url, data=post_data, headers={
                    'Content-Type': self.headers.get('Content-Type', 'application/json'),
                    'User-Agent': 'PanSou-Proxy/1.0'
                }, timeout=30)
                
                # 设置响应头
                self.send_response(response.status_code)
                self.send_header('Content-type', response.headers.get('Content-Type', 'application/json'))
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type')
                self.end_headers()
                
                # 返回响应内容
                self.wfile.write(response.content)
                return
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                error_response = json.dumps({
                    'error': 'POST request failed',
                    'message': str(e)
                })
                self.wfile.write(error_response.encode('utf-8'))
                return
        
        # 其他POST请求返回404
        self.send_response(404)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        error_response = json.dumps({'error': 'Not found'})
        self.wfile.write(error_response.encode('utf-8'))

if __name__ == "__main__":
    print(f"🚀 PanSou 前端服务器启动中...")
    print(f"📱 访问地址: http://localhost:{PORT}")
    print(f"🔗 API代理: {API_BASE_URL}")
    print(f"⏹️  按 Ctrl+C 停止服务")
    print("-" * 50)
    
    with socketserver.TCPServer(("", PORT), PanSouHandler) as httpd:
        print(f"✅ 服务器已启动，监听端口 {PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 服务器已停止")
