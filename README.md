# 🧠 AI 知识沉淀与自动闪卡生成系统

将 AI IDE（VSCode Copilot、Antigravity）和网页端 AI（Gemini、Claude等）的对话记录自动沉淀到 Notion 知识库，并生成 Anki 闪卡用于知识复习。

## ✨ 功能特性

- **多数据源接入**：支持 VSCode Copilot、Antigravity 本地对话，以及通过 AI Exporter 插件导入的网页端 AI 对话
- **AI 智能压缩**：对冗长的 IDE 对话，先通过大模型进行精炼总结，再写入 Notion，避免内容冗余
- **自动分类打标**：调用 LLM 为每条知识自动生成分类标签（如：Python、Prompt Engineering、数据工程等）
- **Anki 闪卡自动生成**：从知识内容中提取核心 Q&A 问答对，自动推送到本地 Anki 软件
- **Windows 定时任务**：配置后可全自动在后台运行，无需手动干预

## 🏗️ 系统架构

```
[数据采集层]
  ├── VSCode Copilot (本地 SQLite 解析)
  ├── Antigravity 对话日志
  └── 网页端 AI (AI Exporter 浏览器插件 → Notion)
          ↓
[AI 压缩层] (DeepSeek / Gemini)
  └── 长对话精炼总结
          ↓
[Notion 知识库] (统一中枢)
  └── 字段: 标题 | 来源 | 分类标签 | 状态 | 内容
          ↓
[AI 加工层] (DeepSeek / Gemini)
  └── 提取核心知识点 → 生成 Q&A 问答对
          ↓
[Anki 闪卡] (via AnkiConnect)
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 然后用编辑器打开 .env，填入你的各项 API Key
```

### 3. 配置 Notion
- 在 [Notion 开发者平台](https://www.notion.so/my-integrations) 创建一个内部集成，获取 `API Token`
- 打开你的知识库 Database 页面，点击右上角 `···` → `集成` → 搜索并连接你的集成
- 从 Database 页面 URL 中复制 Database ID，填入 `.env`

### 4. 配置 Anki
- 安装 [Anki 桌面版](https://apps.ankiweb.net/)
- 在 Anki 中安装 `AnkiConnect` 插件（插件 ID：`2055492159`）
- 重启 Anki 并保持其在后台运行

### 5. 运行

```bash
# 提取本地 IDE 对话 → AI 压缩 → 写入 Notion
python extract_ide_chats.py

# 读取 Notion 未处理记录 → 生成 Anki 闪卡
python ai_anki_processor.py
```

## 📁 项目结构

```
Knowledge collect/
├── .env.example          # 环境变量模板
├── .gitignore
├── requirements.txt
├── extract_ide_chats.py  # IDE 对话提取 + AI 压缩 + Notion 写入
├── ai_anki_processor.py  # AI 打标 + Anki 闪卡生成
└── README.md
```

## ⚙️ 自动化（Windows 定时任务）

详见 `setup_scheduler.bat` 脚本，可一键配置每日自动运行。

## 🔑 环境变量说明

| 变量名 | 说明 |
|---|---|
| `NOTION_API_KEY` | Notion Integration 的 Secret Token |
| `NOTION_DATABASE_ID` | 目标知识库数据库的 ID |
| `DEEPSEEK_API_KEY` | DeepSeek API Key |
| `GEMINI_API_KEY` | Google Gemini API Key |
| `ANKI_CONNECT_URL` | AnkiConnect 地址，默认 `http://localhost:8765` |
| `ANKI_DECK_NAME` | Anki 牌组名称，默认 `AI_Knowledge_Base` |
