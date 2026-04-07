# LLM Leaderboard Monitor

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

自动化监控权威 LLM 评测榜单，每周自动生成周报报告。

## 🎯 特点

- ✅ **权威性**: 仅监控学术性和社区驱动的榜单（LiveBench, LMSYS Arena, Papers With Code）
- ✅ **无商业化**: 数据源均为非营利性评测平台，无厂商投放
- ✅ **全自动**: 每周一上午 9:00 自动运行，无需人工干预
- ✅ **可追溯**: 保存历史数据，支持趋势分析
- ✅ **可配置**: 通过 YAML 配置文件灵活控制监控的数据源

## 📊 监控的数据源

| 榜单 | 官网 | 运营机构 | 评测方式 |
|-----|------|---------|---------|
| **LiveBench** | [livebench.ai](https://livebench.ai/) | ICLR 2025 论文项目 | 客观题测试 |
| **LMSYS Arena** | [arena.lmsys.org](https://arena.lmsys.org/) | UCSD LMSYS Org | 众包投票 (Elo) |
| **Papers With Code** | [paperswithcode.com](https://paperswithcode.com/) | 社区维护 | 学术论文 benchmark |

## 🚀 快速开始

### 安装依赖

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/llm-leaderboard-monitor.git
cd llm-leaderboard-monitor

# 安装依赖
pip install -r requirements.txt
```

### 配置

```bash
# 复制示例配置文件（如果 config.yaml 不存在）
cp config.example.yaml config.yaml

# 编辑配置文件（可选）
# 通过修改 config.yaml 来控制监控哪些测评网站
vim config.yaml
```

### 手动运行

```bash
python llm_leaderboard_monitor.py
```

### 设置定时任务（macOS）

```bash
# 复制 plist 文件到 LaunchAgents
cp com.llm.monitor.plist ~/Library/LaunchAgents/

# 加载任务
launchctl load ~/Library/LaunchAgents/com.llm.monitor.plist
```

### 设置定时任务（Linux - cron）

```bash
crontab -e
# 添加以下行（每周一 9:00 运行）
0 9 * * 1 cd /path/to/llm-leaderboard-monitor && python3 llm_leaderboard_monitor.py
```

## 📁 输出

运行后会在 `llm_leaderboard_reports/` 目录生成：

- **Markdown 报告**: `LLM_Leaderboard_Weekly_YYYYMMDD.md`
- **JSON 数据**: `LLM_Leaderboard_Weekly_YYYYMMDD.json`

## ⚙️ 配置说明

通过修改 `config.yaml` 文件，你可以灵活控制：

### 1. 启用/禁用数据源

```yaml
sources:
  livebench:
    enabled: true      # true=启用, false=禁用
  
  lmsys_arena:
    enabled: true
  
  papers_with_code:
    enabled: true
    tasks:
      - name: "language-modelling"
        enabled: true   # 可单独控制每个任务
```

### 2. 调整全局设置

```yaml
global:
  schedule_day: 1        # 每周几运行（1=周一）
  schedule_time: "09:00" # 运行时间
  top_n: 10              # 获取 Top N 模型
  timeout: 30            # 请求超时时间
  headless: true         # 是否使用无头浏览器
```

### 3. 添加新的数据源

在 `config.yaml` 的 `sources` 部分添加新的配置，然后在 `llm_leaderboard_monitor.py` 中添加对应的爬取函数。

完整的配置示例请查看 `config.example.yaml`。

## 🛠️ 系统要求

- Python 3.8+
- Google Chrome 浏览器
- 稳定的网络连接（部分网站需要科学上网）

## 📋 文件说明

```
.
├── llm_leaderboard_monitor.py    # 主程序
├── config.yaml                    # 配置文件（控制监控哪些网站）
├── config.example.yaml           # 配置文件示例
├── requirements.txt               # Python 依赖
├── install.sh                     # 快速安装脚本
├── com.llm.monitor.plist         # macOS 定时任务配置
├── .gitignore                     # Git 忽略文件
└── README.md                      # 本文件
```

## 🔍 查看报告

```bash
# 查看最新报告
ls -lt llm_leaderboard_reports/*.md | head -1

# 查看所有报告
ls llm_leaderboard_reports/
```

## 📝 报告示例

```markdown
# LLM 权威榜单周报

**报告周期**: 2026-03-31 ~ 2026-04-07
**数据来源**: LiveBench, LMSYS Arena, Papers With Code

## 🏆 LiveBench Top 3

| 排名 | 模型 | 机构 | 综合得分 |
|:---:|------|------|:--------:|
| 1 | GPT-5.4 Thinking | OpenAI | 80.28 |
| 2 | Gemini 3.1 Pro | Google | 79.93 |
| 3 | Claude 4.6 Opus | Anthropic | 76.33 |
```

## 🤝 贡献

欢迎提交 Issue 和 PR！

## 📄 许可证

MIT License

## 🙏 致谢

- [LiveBench](https://livebench.ai/) - ICLR 2025 论文项目
- [LMSYS Arena](https://arena.lmsys.org/) - UCSD LMSYS Org
- [Papers With Code](https://paperswithcode.com/) - 社区维护

---

*本工具仅用于学术研究和信息追踪，数据版权归原榜单所有*
