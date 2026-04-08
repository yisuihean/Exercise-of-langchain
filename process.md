# LangChain + MiniMax 跑通清单

## 0. 前置条件
- 已激活虚拟环境：`.\.venv\Scripts\Activate.ps1`
- 已安装依赖：`langchain`、`langchain-openai`、`python-dotenv`
- `.env` 已配置：
  - `MINIMAX_API_KEY=...`
  - `MINIMAX_BASE_URL=...`
  - `MINIMAX_MODEL=MiniMax-M2.7`（可改）

## 1. 先跑通核心调用（对应文档 §01）
- 运行：`.\.venv\Scripts\python.exe .\main.py`
- 预期：控制台返回一段中文说明（LCEL 解释）
- 如果失败：
  - `Missing MINIMAX_API_KEY` -> 补齐 key
  - `Missing MINIMAX_BASE_URL` -> 补齐 endpoint
  - 401/403 -> 检查 key 是否有效、模型名是否可用

## 2. 跑通 LCEL（对应文档 §02）
- 当前 `main.py` 已是 LCEL 结构：
  - `ChatPromptTemplate`
  - `ChatOpenAI(base_url=MINIMAX_BASE_URL)`
  - `StrOutputParser`
- 建议继续测试：
  - 改 `question` 内容
  - 把 `invoke` 改成 `stream` 做流式输出

## 3. Agent / RAG 学习顺序（对齐原文档）
- Agent（§03）：先写两个本地工具函数，再接 `create_react_agent`
- RAG（§04）：先本地文本切分 + Chroma，最后再接云向量库
- Memory/LangGraph（§05/§06）：在前两步稳定后再上

## 4. 注意事项
- 你现在是用 MiniMax 的 OpenAI 兼容接口，不是 OpenAI 官方 endpoint。
- 如果需要彻底避免误用 OpenAI，可删除 `.env` 里的 `OPENAI_API_KEY`。
