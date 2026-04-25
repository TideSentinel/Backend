#!/bin/bash

# 全网热点监控系统启动脚本

echo "================================"
echo "全网热点监控系统"
echo "================================"

# 检查虚拟环境
if [ ! -d ".venv" ]; then
    echo "未检测到虚拟环境，正在创建..."
    python3 -m venv .venv
    echo "虚拟环境创建完成"
fi

# 激活虚拟环境
source .venv/bin/activate

# 安装依赖
echo "正在检查依赖..."
pip install -r requirements.txt -q

# 检查.env文件
if [ ! -f ".env" ]; then
    echo "警告: 未找到.env文件，请先配置数据库连接"
    echo "可以复制.env.example并修改："
    echo "  cp .env.example .env"
    exit 1
fi

# 启动服务
echo "正在启动服务..."
PYTHONPATH="$(pwd)" python app/main.py
