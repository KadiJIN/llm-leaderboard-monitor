# LLM Leaderboard Monitor

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Languages / 语言 / Langues / 言語 / 언어 / Idiomas:**
[English](#english) | [中文](#中文) | [Français](#français) | [日本語](#日本語) | [한국어](#한국어) | [Español](#español)

---

<a name="english"></a>
## 🇺🇸 English

Automated monitoring tool for authoritative LLM evaluation leaderboards. Generates weekly reports automatically.

### ✨ Features

- ✅ **Authoritative**: Only monitors academic and community-driven leaderboards (LiveBench, LMSYS Arena, Papers With Code)
- ✅ **Non-commercial**: Data sources are all non-profit evaluation platforms, no vendor bias
- ✅ **Fully Automated**: Runs automatically every Monday at 9:00 AM, no manual intervention required
- ✅ **Traceable**: Saves historical data for trend analysis
- ✅ **Configurable**: Flexible control over monitored data sources via YAML configuration file

### 📊 Data Sources

| Leaderboard | Website | Operator | Evaluation Method |
|------------|---------|----------|-------------------|
| **LiveBench** | [livebench.ai](https://livebench.ai/) | ICLR 2025 Paper Project | Objective Testing |
| **LMSYS Arena** | [arena.lmsys.org](https://arena.lmsys.org/) | UCSD LMSYS Org | Crowdsourcing (Elo) |
| **Papers With Code** | [paperswithcode.com](https://paperswithcode.com/) | Community Maintained | Academic Benchmarks |

### 🚀 Quick Start

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/llm-leaderboard-monitor.git
cd llm-leaderboard-monitor

# Install dependencies
pip install -r requirements.txt

# Copy configuration
cp config.example.yaml config.yaml

# Run
python llm_leaderboard_monitor.py
```

### ⚙️ Configuration

Modify `config.yaml` to control which leaderboards to monitor:

```yaml
sources:
  livebench:
    enabled: true
  lmsys_arena:
    enabled: true
  papers_with_code:
    enabled: true
```

---

<a name="中文"></a>
## 🇨🇳 中文

自动化监控权威 LLM 评测榜单，每周自动生成周报报告。

### ✨ 特点

- ✅ **权威性**: 仅监控学术性和社区驱动的榜单
- ✅ **无商业化**: 数据源均为非营利性评测平台
- ✅ **全自动**: 每周一上午 9:00 自动运行
- ✅ **可追溯**: 保存历史数据，支持趋势分析
- ✅ **可配置**: 通过 YAML 配置文件灵活控制

### 📊 监控的数据源

| 榜单 | 官网 | 运营机构 | 评测方式 |
|-----|------|---------|---------|
| **LiveBench** | [livebench.ai](https://livebench.ai/) | ICLR 2025 论文项目 | 客观题测试 |
| **LMSYS Arena** | [arena.lmsys.org](https://arena.lmsys.org/) | UCSD LMSYS Org | 众包投票 (Elo) |
| **Papers With Code** | [paperswithcode.com](https://paperswithcode.com/) | 社区维护 | 学术论文 benchmark |

### 🚀 快速开始

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/llm-leaderboard-monitor.git
cd llm-leaderboard-monitor

# 安装依赖
pip install -r requirements.txt

# 复制配置
cp config.example.yaml config.yaml

# 运行
python llm_leaderboard_monitor.py
```

### ⚙️ 配置

修改 `config.yaml` 控制监控哪些榜单：

```yaml
sources:
  livebench:
    enabled: true
  lmsys_arena:
    enabled: true
  papers_with_code:
    enabled: true
```

---

<a name="français"></a>
## 🇫🇷 Français

Outil de surveillance automatisé pour les classements d'évaluation LLM faisant autorité. Génère des rapports hebdomadaires automatiquement.

### ✨ Caractéristiques

- ✅ **Autoritaire**: Surveille uniquement les classements académiques et communautaires
- ✅ **Non commercial**: Sources de données sans but lucratif, sans biais
- ✅ **Entièrement automatisé**: S'exécute automatiquement tous les lundis à 9h00
- ✅ **Traçable**: Sauvegarde les données historiques pour l'analyse des tendances
- ✅ **Configurable**: Contrôle flexible via fichier de configuration YAML

### 📊 Sources de données

| Classement | Site web | Opérateur | Méthode d'évaluation |
|-----------|----------|-----------|---------------------|
| **LiveBench** | [livebench.ai](https://livebench.ai/) | Projet ICLR 2025 | Test objectif |
| **LMSYS Arena** | [arena.lmsys.org](https://arena.lmsys.org/) | UCSD LMSYS Org | Crowdsourcing (Elo) |
| **Papers With Code** | [paperswithcode.com](https://paperswithcode.com/) | Maintenu par la communauté | Benchmarks académiques |

### 🚀 Démarrage rapide

```bash
# Cloner le dépôt
git clone https://github.com/YOUR_USERNAME/llm-leaderboard-monitor.git
cd llm-leaderboard-monitor

# Installer les dépendances
pip install -r requirements.txt

# Copier la configuration
cp config.example.yaml config.yaml

# Exécuter
python llm_leaderboard_monitor.py
```

### ⚙️ Configuration

Modifiez `config.yaml` pour contrôler quels classements surveiller:

```yaml
sources:
  livebench:
    enabled: true
  lmsys_arena:
    enabled: true
  papers_with_code:
    enabled: true
```

---

<a name="日本語"></a>
## 🇯🇵 日本語

権威あるLLM評価リーダーボードの自動監視ツール。週次レポートを自動生成します。

### ✨ 特徴

- ✅ **権威性**: 学術的およびコミュニティ主導のリーダーボードのみを監視
- ✅ **非営利**: 非営利評価プラットフォームのデータソース、ベンダーバイアスなし
- ✅ **完全自動化**: 毎週月曜日午前9時に自動実行
- ✅ **追跡可能**: 傾向分析のための履歴データを保存
- ✅ **設定可能**: YAML設定ファイルによる柔軟な制御

### 📊 データソース

| リーダーボード | ウェブサイト | 運営 | 評価方法 |
|-------------|------------|------|---------|
| **LiveBench** | [livebench.ai](https://livebench.ai/) | ICLR 2025論文プロジェクト | 客観テスト |
| **LMSYS Arena** | [arena.lmsys.org](https://arena.lmsys.org/) | UCSD LMSYS Org | クラウドソーシング (Elo) |
| **Papers With Code** | [paperswithcode.com](https://paperswithcode.com/) | コミュニティ維持 | 学術ベンチマーク |

### 🚀 クイックスタート

```bash
# リポジトリをクローン
git clone https://github.com/YOUR_USERNAME/llm-leaderboard-monitor.git
cd llm-leaderboard-monitor

# 依存関係をインストール
pip install -r requirements.txt

# 設定をコピー
cp config.example.yaml config.yaml

# 実行
python llm_leaderboard_monitor.py
```

### ⚙️ 設定

`config.yaml`を変更して監視するリーダーボードを制御:

```yaml
sources:
  livebench:
    enabled: true
  lmsys_arena:
    enabled: true
  papers_with_code:
    enabled: true
```

---

<a name="한국어"></a>
## 🇰🇷 한국어

권위 있는 LLM 평가 리더보드 자동 모니터링 도구. 매주 자동으로 보고서를 생성합니다.

### ✨ 특징

- ✅ **권위성**: 학술 및 커뮤니티 주도 리더보드만 모니터링
- ✅ **비상업적**: 비영利 평가 플랫폼의 데이터 소스, 벤더 편향 없음
- ✅ **완전 자동화**: 매주 월요일 오전 9시에 자동 실행
- ✅ **추적 가능**: 트렌드 분석을 위한 역사적 데이터 저장
- ✅ **구성 가능**: YAML 구성 파일을 통한 유연한 제어

### 📊 데이터 소스

| 리더보드 | 웹사이트 | 운영자 | 평가 방법 |
|---------|---------|--------|----------|
| **LiveBench** | [livebench.ai](https://livebench.ai/) | ICLR 2025 논문 프로젝트 | 객관식 테스트 |
| **LMSYS Arena** | [arena.lmsys.org](https://arena.lmsys.org/) | UCSD LMSYS Org | 크라우드소싱 (Elo) |
| **Papers With Code** | [paperswithcode.com](https://paperswithcode.com/) | 커뮤니티 유지보수 | 학술 벤치마크 |

### 🚀 빠른 시작

```bash
# 저장소 클론
git clone https://github.com/YOUR_USERNAME/llm-leaderboard-monitor.git
cd llm-leaderboard-monitor

# 의존성 설치
pip install -r requirements.txt

# 설정 복사
cp config.example.yaml config.yaml

# 실행
python llm_leaderboard_monitor.py
```

### ⚙️ 설정

`config.yaml`을 수정하여 모니터링할 리더보드 제어:

```yaml
sources:
  livebench:
    enabled: true
  lmsys_arena:
    enabled: true
  papers_with_code:
    enabled: true
```

---

<a name="español"></a>
## 🇪🇸 Español

Herramienta de monitoreo automatizado para tablas de clasificación de evaluación LLM autorizadas. Genera informes semanales automáticamente.

### ✨ Características

- ✅ **Autorizado**: Solo monitorea tablas de clasificación académicas y dirigidas por la comunidad
- ✅ **No comercial**: Fuentes de datos de plataformas de evaluación sin fines de lucro, sin sesgo
- ✅ **Totalmente automatizado**: Se ejecuta automáticamente todos los lunes a las 9:00 AM
- ✅ **Trazable**: Guarda datos históricos para análisis de tendencias
- ✅ **Configurable**: Control flexible mediante archivo de configuración YAML

### 📊 Fuentes de datos

| Tabla de clasificación | Sitio web | Operador | Método de evaluación |
|----------------------|-----------|----------|---------------------|
| **LiveBench** | [livebench.ai](https://livebench.ai/) | Proyecto de papel ICLR 2025 | Prueba objetiva |
| **LMSYS Arena** | [arena.lmsys.org](https://arena.lmsys.org/) | UCSD LMSYS Org | Crowdsourcing (Elo) |
| **Papers With Code** | [paperswithcode.com](https://paperswithcode.com/) | Mantenido por la comunidad | Benchmarks académicos |

### 🚀 Inicio rápido

```bash
# Clonar repositorio
git clone https://github.com/YOUR_USERNAME/llm-leaderboard-monitor.git
cd llm-leaderboard-monitor

# Instalar dependencias
pip install -r requirements.txt

# Copiar configuración
cp config.example.yaml config.yaml

# Ejecutar
python llm_leaderboard_monitor.py
```

### ⚙️ Configuración

Modifique `config.yaml` para controlar qué tablas de clasificación monitorear:

```yaml
sources:
  livebench:
    enabled: true
  lmsys_arena:
    enabled: true
  papers_with_code:
    enabled: true
```

---

## 🤝 Contributing / 贡献 / Contribution / 貢献 / 기여 / Contribución

Issues and PRs are welcome! / 欢迎提交 Issue 和 PR！
Issues et PR sont les bienvenus! / IssueとPRを歓迎します!
이슈와 PR을 환영합니다! / ¡Issues y PRs son bienvenidos!

## 📄 License / 许可证 / Licence / ライセンス / 라이선스 / Licencia

MIT License

## 🙏 Acknowledgments / 致谢 / Remerciements / 謝辞 / 감사의 말 / Agradecimientos

- [LiveBench](https://livebench.ai/) - ICLR 2025
- [LMSYS Arena](https://arena.lmsys.org/) - UCSD LMSYS Org
- [Papers With Code](https://paperswithcode.com/) - Community Maintained / 社区维护 / Maintenu par la communauté / コミュニティ維持 / 커뮤니티 유지보수 / Mantenido por la comunidad

---

*This tool is for academic research and information tracking only. / 本工具仅用于学术研究和信息追踪。/
Cet outil est uniquement destiné à la recherche académique. /
このツールは学術研究と情報追跡のみを目的としています。/
이 도구는 학술 연구 및 정보 추적용입니다。/
Esta herramienta es solo para investigación académica.*
