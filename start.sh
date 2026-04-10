#!/bin/bash
# 快速启动脚本

echo "商品購入与履历照会システム - 启动脚本"
echo "======================================"

# 检查 Docker 是否安装
if ! command -v docker &> /dev/null; then
    echo "❌ Docker 未安装。请先安装 Docker Desktop"
    exit 1
fi

# 检查 Docker Compose 是否安装
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose 未安装"
    exit 1
fi

echo "✅ Docker 和 Docker Compose 已安装"
echo ""

# 启动 Docker 容器
echo "🚀 启动 Docker 容器..."
docker-compose up

echo ""
echo "✅ 应用已启动！"
echo ""
echo "访问地址:"
echo "- 前端: http://localhost:5173"
echo "- 后端 API: http://localhost:5000"
echo "- 数据库: localhost:5432"
echo ""
echo "初始登录信息:"
echo "- 邮箱: test@example.com"
echo "- 密码: test"
echo ""
echo "按 Ctrl+C 停止服务"
