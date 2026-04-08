from dotenv import load_dotenv
load_dotenv()  # 必须在 import langchain 之前调用
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
def add_context(inputs):
    inputs["question"] = f"[LangChain 教程] " + inputs["question"]
    return inputs

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个专业的 {role}，请用中文简洁地回答。"),
    ("human",  "{question}"),
])

llm = ChatOpenAI(
    model=os.getenv("MODEL_NAME"),
    api_key=os.getenv("MINIMAX_API_KEY"),
    base_url=os.getenv("MINIMAX_BASE_URL"),
    )

chain_with_context = (
    RunnableLambda(add_context)   # 步骤1：预处理输入
    | prompt                        # 步骤2：填充提示词模板
    | llm                           # 步骤3：LangChain LLM 生成
    | StrOutputParser()            # 步骤4：解析输出
)
result = chain_with_context.invoke({
    "role": "AI 助手",
    "question": "这是有效输出吗"
})
print(result)