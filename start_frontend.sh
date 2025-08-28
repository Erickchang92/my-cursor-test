#!/bin/bash

echo "🚀 启动 PanSou 前端服务..."
echo "📱 访问地址: http://localhost:8081"
echo "🔗 API服务: http://localhost:8888"
echo "⏹️  按 Ctrl+C 停止服务"
echo "-" * 50

# 检查后端API服务是否运行
if ! curl -s http://localhost:8888/api/health > /dev/null; then
    echo "❌ 后端API服务未运行，请先启动Docker容器："
    echo "   docker compose up -d"
    exit 1
fi

echo "✅ 后端API服务正常运行"

# 启动前端服务器
python3 simple_server.py
