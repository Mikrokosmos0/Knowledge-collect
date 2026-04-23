# 知识沉淀与自动闪卡生成项目架构设计 (已确认版本)

## 背景与需求分析
根据您的选择，我们现在的系统架构已经非常明确：
1. **统一数据源**：Notion 数据库。
2. **数据源采集**：
   - 网页端：使用您手头的 **AI Exporter** 浏览器插件进行手动收集，推送到 Notion。
   - IDE端：本地通过脚本提取 **VSCode Copilot** 和 **Antigravity** 的对话记录。
3. **AI 加工引擎**：使用 **DeepSeek API** 或 **Gemini API** 对 Notion 中的对话记录进行总结、打标和问答对生成。
4. **闪卡目的地**：使用本地运行的 **Anki** 软件（通过 AnkiConnect 插件通信）。
5. **自动化方式**：**Windows 定时任务** 后台自动流转。

## User Review Required
> [!IMPORTANT]
> 这是最终版的执行计划。如果您对以下架构设计没有异议，请回复“确认”或直接让我“开始执行”，我将立刻为您生成所有的代码并建立 Task 列表！

## Proposed Changes (核心执行方案)

为了实现这个工作流，我们将在项目目录 `c:\Users\23225\Desktop\project\Knowledge collect` 下创建和完善以下几个核心模块。

### 1. 配置模块与环境准备
#### [NEW] `.env` 配置文件
存放您的各项密钥：
- `NOTION_API_KEY`: Notion 的 Integration Token
- `NOTION_DATABASE_ID`: 知识库的主库 ID
- `DEEPSEEK_API_KEY` / `GEMINI_API_KEY`: 您选择的大模型 API Key

#### [MODIFY] `requirements.txt`
增加所需要的依赖：`notion-client`, `openai` (用于调用 DeepSeek 兼容接口), `google-generativeai` 等。

### 2. 本地 IDE 对话提取器 (Ingestion)
#### [NEW] `extract_ide_chats.py`
这是一个专门负责收集本地 IDE 对话并上传 Notion 的脚本。
- **VSCode Copilot 解析**：扫描 `%APPDATA%\Code\User\workspaceStorage` 下的所有 SQLite (`state.vscdb`) 文件，提取其中的 copilot chat 内容，并记录最后同步时间以防重复上传。
- **Antigravity 解析**：扫描 `C:\Users\23225\.gemini\antigravity\brain` 目录下的系统日志记录，提取您的历史对话。
- **长文本压缩与总结 (New)**：由于 IDE 对话往往极为冗长，且包含大量代码片段，在写入 Notion 之前，此脚本会先调用 LLM (DeepSeek/Gemini) 接口，对长对话进行“去重、提炼核心思路、剔除冗余代码”的压缩总结，提取出高质量的“知识干货”。
- **Notion 写入**：将压缩后的 Markdown 内容调用 Notion API 写入数据库，并将状态标记为“未处理 (Unprocessed)”。

### 3. AI 知识提取与 Anki 闪卡生成器 (Processing & Flashcards)
#### [NEW] `ai_anki_processor.py`
这是系统的中央大脑脚本。
- **拉取数据**：查询 Notion 数据库中状态为 `未处理` 的记录。
- **大模型调用**：使用 Prompt Template，将对话正文发送给 DeepSeek/Gemini，要求它返回 JSON 格式的内容：包含 1-3 个分类标签 (Tags)，以及 2-5 个围绕核心知识点的 Q&A（问答对）。
- **Anki 闪卡生成**：向本地 `http://localhost:8765` 发送请求（AnkiConnect），自动建立牌组 (Deck) 并插入生成的 Q&A 卡片。
- **状态回写**：卡片生成成功后，调用 Notion API 将该条记录的分类补齐，并将状态修改为 `已处理 (Processed)`。

### 4. 自动化部署 (Automation)
#### [NEW] `setup_scheduler.bat` (或提供手工配置指南)
- 提供一个脚本或详细的图文指南，帮助您在 Windows 任务计划程序 (Task Scheduler) 中配置一个任务。
- 设定为例如每日凌晨或每周固定时间，依次执行 `extract_ide_chats.py` 和 `ai_anki_processor.py`。

## Verification Plan (验收标准)
1. `.env` 配置正常工作，能够成功鉴权 Notion 和 LLM API。
2. 运行 `extract_ide_chats.py` 后，能在您的 Notion 库中看到最新产生的 Copilot/Antigravity 聊天记录。
3. 保持 Anki 软件打开，运行 `ai_anki_processor.py` 后，能在 Anki 中看到自动生成的新牌组和闪卡，且 Notion 记录状态发生翻转。
4. 提供清晰的定时任务配置文档，保证工作流能在后台无感运行。
