# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv
# from langchain.agents import initialize_agent
# from langchain_community.tools import TavilySearchResults
# load_dotenv()

# llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
# search_tool=TavilySearchResults(search_depth="basic")
# tools=[search_tool]
# agent=initialize_agent(tools=tools,llm=llm,agent="zero-short-react-description",verbose=True)
# agent.invoke("Give me a funny tweet about today's wheather in Lahore")
# print(result)
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent
from langchain_community.tools import TavilySearchResults

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

search_tool = TavilySearchResults(search_depth="basic")
tools = [search_tool]

agent = create_react_agent(llm, tools)

result = agent.invoke({"messages": [{"role": "user", "content": "Give me a funny tweet about today's weather in Lahore"}]})

# Print the final response
print(result["messages"][-1].content)