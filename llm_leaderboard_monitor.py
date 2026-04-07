#!/usr/bin/env python3
"""
LLM 榜单自动化监控脚本 v2
使用网页爬取方式获取真实的榜单数据
数据来源：LiveBench, LMSYS Arena, Papers With Code
"""

import json
from datetime import datetime, timedelta
from pathlib import Path
import sys

# 检查是否安装了必要的库
try:
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from bs4 import BeautifulSoup
    import pandas as pd
except ImportError as e:
    print(f"❌ 缺少必要的库：{e}")
    print("\n请运行以下命令安装依赖：")
    print("pip install selenium beautifulsoup4 pandas")
    print("pip install webdriver-manager")
    sys.exit(1)

from webdriver_manager.chrome import ChromeDriverManager

# 输出目录
OUTPUT_DIR = Path(__file__).parent / "llm_leaderboard_reports"
OUTPUT_DIR.mkdir(exist_ok=True)


def setup_driver():
    """配置无头浏览器"""
    from selenium.webdriver.chrome.service import Service
    
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver


def fetch_livebench_data(driver):
    """
    获取 LiveBench 数据
    https://livebench.ai/
    """
    print("📊 获取 LiveBench 数据...")
    
    try:
        driver.get("https://livebench.ai/")
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "table"))
        )
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        table = soup.find('table')
        
        top_models = []
        if table:
            rows = table.find_all('tr')[1:]  # 跳过表头
            for row in rows[:10]:
                cols = row.find_all('td')
                if len(cols) >= 5:
                    top_models.append({
                        "rank": cols[0].text.strip(),
                        "name": cols[1].text.strip(),
                        "organization": cols[2].text.strip(),
                        "overall_score": cols[3].text.strip(),
                        "reasoning": cols[4].text.strip() if len(cols) > 4 else ""
                    })
        
        return {
            "source": "LiveBench",
            "url": "https://livebench.ai/",
            "description": "ICLR 2025 Spotlight 论文项目，无污染基准测试",
            "top_models": top_models,
            "fetch_time": datetime.now().isoformat(),
            "status": "success"
        }
        
    except Exception as e:
        print(f"⚠️ LiveBench 获取失败：{e}")
        return {
            "source": "LiveBench",
            "url": "https://livebench.ai/",
            "top_models": [],
            "fetch_time": datetime.now().isoformat(),
            "status": "failed",
            "error": str(e)
        }


def fetch_lmsys_arena_data(driver):
    """
    获取 LMSYS Chatbot Arena 数据
    https://arena.lmsys.org/
    """
    print("📊 获取 LMSYS Arena 数据...")
    
    try:
        driver.get("https://arena.lmsys.org/")
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CLASS_NAME, "leaderboard-table"))
        )
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        table = soup.find('table', class_='leaderboard-table')
        
        top_models = []
        if table:
            rows = table.find_all('tr')[1:]  # 跳过表头
            for row in rows[:10]:
                cols = row.find_all('td')
                if len(cols) >= 4:
                    top_models.append({
                        "rank": cols[0].text.strip(),
                        "name": cols[1].text.strip(),
                        "organization": cols[2].text.strip(),
                        "elo_score": cols[3].text.strip(),
                        "votes": cols[4].text.strip() if len(cols) > 4 else ""
                    })
        
        return {
            "source": "LMSYS Arena",
            "url": "https://arena.lmsys.org/",
            "description": "UCSD LMSYS Org 运营，Elo 评级系统，众包式评测",
            "top_models": top_models,
            "fetch_time": datetime.now().isoformat(),
            "status": "success"
        }
        
    except Exception as e:
        print(f"⚠️ LMSYS Arena 获取失败：{e}")
        return {
            "source": "LMSYS Arena",
            "url": "https://arena.lmsys.org/",
            "top_models": [],
            "fetch_time": datetime.now().isoformat(),
            "status": "failed",
            "error": str(e)
        }


def fetch_paperswithcode_data(driver):
    """
    获取 Papers With Code 数据
    https://paperswithcode.com/
    """
    print("📊 获取 Papers With Code 数据...")
    
    try:
        # 访问语言模型相关任务页面
        driver.get("https://paperswithcode.com/sota/language-modelling")
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "table"))
        )
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        tables = soup.find_all('table')
        
        top_models = []
        if tables:
            table = tables[0]  # 第一个表格
            rows = table.find_all('tr')[1:]  # 跳过表头
            for row in rows[:10]:
                cols = row.find_all('td')
                if len(cols) >= 3:
                    model_name = cols[0].text.strip()
                    score = cols[1].text.strip()
                    paper_link = cols[2].find('a')['href'] if cols[2].find('a') else ""
                    
                    top_models.append({
                        "name": model_name,
                        "score": score,
                        "paper_url": paper_link,
                        "task": "Language Modelling"
                    })
        
        return {
            "source": "Papers With Code",
            "url": "https://paperswithcode.com/",
            "description": "学术论文与代码榜单，涵盖多个 NLP 任务 benchmark",
            "top_models": top_models,
            "fetch_time": datetime.now().isoformat(),
            "status": "success"
        }
        
    except Exception as e:
        print(f"⚠️ Papers With Code 获取失败：{e}")
        return {
            "source": "Papers With Code",
            "url": "https://paperswithcode.com/",
            "top_models": [],
            "fetch_time": datetime.now().isoformat(),
            "status": "failed",
            "error": str(e)
        }


def generate_markdown_report(data_list, report_date):
    """生成 Markdown 格式的周报"""
    
    # 检查哪些榜单获取成功
    successful_sources = [d["source"] for d in data_list if d.get("status") == "success"]
    
    report_content = f"""# LLM 权威榜单周报

**报告周期**: {(report_date - timedelta(days=7)).strftime('%Y-%m-%d')} ~ {report_date.strftime('%Y-%m-%d')}
**生成时间**: {datetime.now().strftime("%Y-%m-%d %H:%M")}
**数据来源**: {', '.join(successful_sources) if successful_sources else '暂无数据'}

---

## 📋 数据源说明

本报告的榜单数据来源于以下**学术性和社区驱动**的评测平台，**无商业化投放**：

| 榜单名称 | 运营机构 | 评测方式 | 特点 |
|---------|---------|---------|------|
| **LiveBench** | ICLR 2025 论文项目 | 客观题测试 | 定期更新题目，避免测试集污染 |
| **LMSYS Arena** | UCSD LMSYS Org | 众包投票 (Elo) | 真实用户偏好，反映实际体验 |
| **Papers With Code** | 社区维护 | 学术论文 benchmark | 覆盖多任务，学术导向 |

---

## 🏆 各榜单 Top 10

"""
    
    # LiveBench 数据
    livebench = next((d for d in data_list if d["source"] == "LiveBench"), None)
    report_content += f"""### 1. LiveBench
*链接：https://livebench.ai/* · 更新时间：{livebench.get('fetch_time', 'N/A')[:16] if livebench else 'N/A'}*

"""
    
    if livebench and livebench.get("top_models"):
        report_content += "| 排名 | 模型 | 机构 | 综合得分 | 推理得分 |\n"
        report_content += "|:---:|------|------|:--------:|----------|\n"
        for model in livebench["top_models"]:
            report_content += f"| {model.get('rank', '-')} | {model.get('name', 'N/A')} | {model.get('organization', 'N/A')} | {model.get('overall_score', '-')} | {model.get('reasoning', '-')} |\n"
    else:
        report_content += "**⚠️ 数据获取失败**，请稍后查看官网\n"
    
    # LMSYS Arena 数据
    lmsys = next((d for d in data_list if d["source"] == "LMSYS Arena"), None)
    report_content += f"""
### 2. LMSYS Arena
*链接：https://arena.lmsys.org/* · 更新时间：{lmsys.get('fetch_time', 'N/A')[:16] if lmsys else 'N/A'}*

"""
    
    if lmsys and lmsys.get("top_models"):
        report_content += "| 排名 | 模型 | 机构 | Elo 评分 | 投票数 |\n"
        report_content += "|:---:|------|------|:--------:|:------:|\n"
        for model in lmsys["top_models"]:
            report_content += f"| {model.get('rank', '-')} | {model.get('name', 'N/A')} | {model.get('organization', 'N/A')} | {model.get('elo_score', '-')} | {model.get('votes', '-')} |\n"
    else:
        report_content += "**⚠️ 数据获取失败**，请稍后查看官网\n"
    
    # Papers With Code 数据
    pwc = next((d for d in data_list if d["source"] == "Papers With Code"), None)
    report_content += f"""
### 3. Papers With Code
*链接：https://paperswithcode.com/* · 更新时间：{pwc.get('fetch_time', 'N/A')[:16] if pwc else 'N/A'}*

"""
    
    if pwc and pwc.get("top_models"):
        report_content += "| 排名 | 模型 | 任务 | 得分 | 论文 |\n"
        report_content += "|:---:|------|------|:----:|------|\n"
        for i, model in enumerate(pwc["top_models"], 1):
            paper_link = model.get('paper_url', '')
            if paper_link:
                paper_link = f"[链接]({paper_link})"
            report_content += f"| {i} | {model.get('name', 'N/A')} | {model.get('task', 'N/A')} | {model.get('score', '-')} | {paper_link} |\n"
    else:
        report_content += "**⚠️ 数据获取失败**，请稍后查看官网\n"
    
    report_content += f"""
---

## 📊 数据获取状态

| 榜单 | 状态 | 更新时间 |
|------|:----:|---------|
| LiveBench | {'✅' if livebench and livebench.get('status') == 'success' else '❌'} | {livebench.get('fetch_time', 'N/A')[:10] if livebench else 'N/A'} |
| LMSYS Arena | {'✅' if lmsys and lmsys.get('status') == 'success' else '❌'} | {lmsys.get('fetch_time', 'N/A')[:10] if lmsys else 'N/A'} |
| Papers With Code | {'✅' if pwc and pwc.get('status') == 'success' else '❌'} | {pwc.get('fetch_time', 'N/A')[:10] if pwc else 'N/A'} |

---

## 💡 使用说明

### 查看完整榜单
- **LiveBench**: https://livebench.ai/
- **LMSYS Arena**: https://arena.lmsys.org/
- **Papers With Code**: https://paperswithcode.com/sota/language-modelling

### 历史报告
所有历史报告保存在：`{OUTPUT_DIR}` 目录

### 趋势分析
需要积累 4 周以上数据才能进行有效的趋势对比分析

---

## ⚙️ 技术说明

- **自动化方式**: Selenium + BeautifulSoup 网页爬取
- **更新频率**: 每周一上午 9:00 自动运行
- **报告格式**: Markdown (.md)
- **数据保存**: 同时保存 JSON 原始数据便于后续分析

---

*本报告由自动化脚本生成 · 数据来源均为公开学术榜单 · 无商业化投放*
"""
    
    return report_content


def save_report(content, report_date, data_list):
    """保存报告为 Markdown 和 JSON 文件"""
    
    # 保存 Markdown 报告
    md_filename = f"LLM_Leaderboard_Weekly_{report_date.strftime('%Y%m%d')}.md"
    md_filepath = OUTPUT_DIR / md_filename
    
    with open(md_filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"\n✅ Markdown 报告已保存：{md_filepath}")
    
    # 保存 JSON 原始数据
    json_filename = f"LLM_Leaderboard_Weekly_{report_date.strftime('%Y%m%d')}.json"
    json_filepath = OUTPUT_DIR / json_filename
    
    with open(json_filepath, 'w', encoding='utf-8') as f:
        json.dump(data_list, f, ensure_ascii=False, indent=2)
    print(f"✅ JSON 数据已保存：{json_filepath}")
    
    return md_filepath


def main():
    """主函数"""
    print("=" * 60)
    print("🤖 LLM 权威榜单自动化监控")
    print("=" * 60)
    
    report_date = datetime.now()
    driver = None
    
    try:
        # 初始化浏览器
        print("\n🌐 启动浏览器...")
        driver = setup_driver()
        
        # 获取各榜单数据
        data_list = []
        
        livebench_data = fetch_livebench_data(driver)
        if livebench_data:
            data_list.append(livebench_data)
        
        # 刷新页面
        driver.refresh()
        
        lmsys_data = fetch_lmsys_arena_data(driver)
        if lmsys_data:
            data_list.append(lmsys_data)
        
        # 刷新页面
        driver.refresh()
        
        pwc_data = fetch_paperswithcode_data(driver)
        if pwc_data:
            data_list.append(pwc_data)
        
        if not data_list:
            print("\n❌ 所有榜单数据获取失败，请检查网络连接")
            return
        
        # 生成报告
        print("\n📝 生成周报...")
        report_content = generate_markdown_report(data_list, report_date)
        
        # 保存报告
        filepath = save_report(report_content, report_date, data_list)
        
        print("\n" + "=" * 60)
        print("✅ 本周监控完成")
        print("=" * 60)
        print(f"\n📁 报告位置：{filepath}")
        print(f"📂 历史报告：{OUTPUT_DIR}")
        
    except Exception as e:
        print(f"\n❌ 执行出错：{e}")
        import traceback
        traceback.print_exc()
    
    finally:
        if driver:
            driver.quit()
            print("\n👋 浏览器已关闭")


if __name__ == "__main__":
    main()
