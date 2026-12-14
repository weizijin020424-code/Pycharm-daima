from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate

# ===== 1. 构建向量知识库（假设文档已预先加载）=====
# documents = load_your_documents()
# vectordb = FAISS.from_documents(documents, OpenAIEmbeddings())
# 此处复用已构建的 vectordb
retriever = vectordb.as_retriever(search_kwargs={"k": 3})

@tool
def company_knowledge_search(query: str) -> str:
    """用于查询企业内部制度知识库。仅当用户询问公司制度、流程、报销、考勤等业务相关问题时调用此工具。
    入参为用户的原问题。"""
    docs = retriever.invoke(query)
    return "\n\n".join([d.page_content for d in docs])

tools = [company_knowledge_search]

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key="your-api-key")

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个企业知识库助手。根据用户问题决定是否调用工具检索内部知识库。"
               "如果问题与公司业务无关，直接回答即可，不要调用工具。"),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,          # 打印完整的 Thought → Action → Observation 日志
    max_iterations=3,      # 强制限制最大工具调用轮次，防止无限循环
)

resp = agent_executor.invoke({"input": "公司的外勤报销流程是什么？"})
print(resp["output"])