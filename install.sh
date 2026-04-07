#!/bin/bash
# LLM 榜单监控 - 快速安装脚本 (macOS/Linux)

echo "======================================"
echo "🤖 LLM 榜单监控 - 快速安装"
echo "======================================"

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 Python3，请先安装 Python 3.8+"
    exit 1
fi

echo "✅ Python 版本：$(python3 --version)"

# 创建虚拟环境
echo ""
echo "📦 创建虚拟环境..."
python3 -m venv venv

# 激活虚拟环境
echo ""
echo "🔌 激活虚拟环境..."
source venv/bin/activate

# 升级 pip
echo ""
echo "⬆️  升级 pip..."
pip install --upgrade pip

# 安装依赖
echo ""
echo "📚 安装依赖库..."
pip install -r requirements.txt

# 测试运行
echo ""
echo "🧪 测试运行..."
python llm_leaderboard_monitor.py

echo ""
echo "======================================"
echo "✅ 安装完成！"
echo "======================================"
echo ""
echo "📁 报告位置：llm_leaderboard_reports/"
echo ""
echo "⏰ 设置定时任务（每周一 9:00）："
echo "   crontab -e"
echo "   添加：0 9 * * 1 cd $(pwd) && $(which python3) llm_leaderboard_monitor.py >> llm_leaderboard_monitor.log 2>&1"
echo ""
echo "📖 详细说明请查看：README_LLM_MONITOR.md"
echo ""
