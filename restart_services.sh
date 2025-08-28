#!/bin/bash

echo "🔄 重启 PanSou 服务..."
echo "=" * 50

# 停止前端服务
echo "1. 停止前端服务..."
pkill -f "python3 simple_server.py" 2>/dev/null || true
sleep 2

# 检查后端服务
echo "2. 检查后端服务..."
if docker compose ps | grep -q "Up"; then
    echo "   ✅ 后端服务正在运行"
else
    echo "   🔄 启动后端服务..."
    docker compose up -d
    sleep 5
fi

# 启动前端服务
echo "3. 启动前端服务..."
python3 simple_server.py &
sleep 3

# 检查服务状态
echo "4. 检查服务状态..."
if lsof -i :8081 > /dev/null 2>&1; then
    echo "   ✅ 前端服务已启动 (端口 8081)"
else
    echo "   ❌ 前端服务启动失败"
    exit 1
fi

if lsof -i :8888 > /dev/null 2>&1; then
    echo "   ✅ 后端服务已启动 (端口 8888)"
else
    echo "   ❌ 后端服务启动失败"
    exit 1
fi

# 测试连接
echo "5. 测试连接..."
if curl -s http://localhost:8888/api/health > /dev/null; then
    echo "   ✅ 后端API连接正常"
else
    echo "   ❌ 后端API连接失败"
fi

if curl -s http://localhost:8081/ > /dev/null; then
    echo "   ✅ 前端服务连接正常"
else
    echo "   ❌ 前端服务连接失败"
fi

echo ""
echo "🎉 服务重启完成！"
echo "📱 访问地址: http://localhost:8081"
echo "🔗 API地址: http://localhost:8888"
echo ""
echo "如果仍有问题，请尝试："
echo "1. 清除浏览器缓存"
echo "2. 使用无痕模式访问"
echo "3. 检查防火墙设置"
echo "4. 重启浏览器"
