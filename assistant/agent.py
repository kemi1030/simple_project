from langchain.chat_models import ChatOpenAI
from langchain.agents import initialize_agent, Tool
from langchain.chains import RetrievalQA
from assistant.retriever import retrieve
from assistant.tools import CheckCpuTool
from assistant.config import OPENAI_API_KEY

llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, temperature=0)
tools = [
    Tool.from_function(CheckCpuTool().run, name="check_cpu"),
]

# RAG chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=lambda q: retrieve(q),
)

agent = initialize_agent(
    tools + [qa_chain],
    llm,
    agent="chat-zero-shot-react-description",
    verbose=True,
)
