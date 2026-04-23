# 知识沉淀与自动闪卡生成项目 - 任务清单

- `[/]` **阶段 1：Notion 基础配置与网页端打通**
  - `[ ]` 指导用户在 Notion 中创建 Database 并设置必须的属性字段。
  - `[ ]` 指导用户获取 Notion API Token 和 Database ID。
  - `[ ]` 指导用户安装并配置 `AI Exporter` 插件。

- `[x]` **阶段 2：环境准备与项目初始化**
  - `[x]` 在 `Knowledge collect` 目录下初始化 Python 项目环境。
  - `[x]` 创建 `.env` 文件用于存放 API Keys (Notion, LLM)。
  - `[x]` 安装必要的依赖库 (`notion-client`, `openai`, `requests` 等)。

- `[ ]` **阶段 3：VSCode Copilot 聊天记录提取器**
  - `[ ]` 编写 Python 脚本扫描 `%APPDATA%\Code\User\workspaceStorage` 目录。
  - `[ ]` 解析 SQLite/JSON 数据，提取 Copilot 会话内容。
  - `[ ]` 格式化为 Markdown。
  - `[ ]` 通过 Notion API 写入到统一知识库数据库中。

- `[ ]` **阶段 4：大模型打标与 Anki 闪卡生成流水线**
  - `[ ]` 编写 Python 脚本定时拉取 Notion 中状态为 "未处理" 的记录。
  - `[ ]` 调用大模型 API（Gemini/DeepSeek）提取核心知识点并生成 QA 问答对。
  - `[ ]` 调用本地 AnkiConnect API 将问答对生成 Anki 闪卡。
  - `[ ]` 更新 Notion 记录状态为 "已处理"。

- `[ ]` **阶段 5：整合与测试**
  - `[ ]` 串联脚本，进行端到端测试。
  - `[ ]` 编写定时任务（Windows Task Scheduler）配置指南。
