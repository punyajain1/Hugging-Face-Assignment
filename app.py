# from typing import TypedDict, Annotated
# from langgraph.graph.message import add_messages
# from langchain_core.messages import AnyMessage, HumanMessage, AIMessage
# from langgraph.prebuilt import ToolNode
# from langgraph.graph import START, StateGraph
# from langgraph.prebuilt import tools_condition
# from langchain_openai import ChatOpenAI
# from tools import guest_info_tool

# # Set up your GitHub token
# GITHUB_TOKEN = ""

# # Initialize LangChain's ChatOpenAI with your custom client
# chat = ChatOpenAI(
#     model_name="gpt-4o", 
#     openai_api_key=GITHUB_TOKEN,
#     openai_api_base="https://models.inference.ai.azure.com",
# )

# tools = [guest_info_tool]
# chat_with_tools = chat.bind_tools(tools)

# # Generate the AgentState and Agent graph
# class AgentState(TypedDict):
#     messages: Annotated[list[AnyMessage], add_messages]

# def assistant(state: AgentState):
#     return {
#         "messages": [chat_with_tools.invoke(state["messages"])],
#     }

# ## The graph
# builder = StateGraph(AgentState)

# # Define nodes: these do the work
# builder.add_node("assistant", assistant)
# builder.add_node("tools", ToolNode(tools))

# # Define edges: these determine how the control flow moves
# builder.add_edge(START, "assistant")
# builder.add_conditional_edges(
#     "assistant",
#     # If the latest message requires a tool, route to tools
#     # Otherwise, provide a direct response
#     tools_condition,
# )
# builder.add_edge("tools", "assistant")
# alfred = builder.compile()

# messages = [HumanMessage(content="Tell me about our guest named 'Lady Ada Lovelace'.")]
# response = alfred.invoke({"messages": messages})

# print("🎩 Alfred's Response:")
# print(response['messages'][-1].content)






#2nd accesing internet
# from langchain_community.tools import DuckDuckGoSearchRun

# search_tool = DuckDuckGoSearchRun()
# results = search_tool.invoke("Who's the current President of France?")
# print(results)




# #3rd getting info from hf
# from langchain.tools import Tool
# from huggingface_hub import list_models

# def get_hub_stats(author: str) -> str:
#     """Fetches the most downloaded model from a specific author on the Hugging Face Hub."""
#     try:
#         # List models from the specified author, sorted by downloads
#         models = list(list_models(author=author, sort="downloads", direction=-1, limit=1))

#         if models:
#             model = models[0]
#             return f"The most downloaded model by {author} is {model.id} with {model.downloads:,} downloads."
#         else:
#             return f"No models found for author {author}."
#     except Exception as e:
#         return f"Error fetching models for {author}: {str(e)}"

# # Initialize the tool
# hub_stats_tool = Tool(
#     name="get_hub_stats",
#     func=get_hub_stats,
#     description="Fetches the most downloaded model from a specific author on the Hugging Face Hub."
# )

# # Example usage
# print(hub_stats_tool("google"))



#4 agent -
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage, HumanMessage, AIMessage
from langgraph.prebuilt import ToolNode
from langgraph.graph import START, StateGraph
from langgraph.prebuilt import tools_condition
from langchain_openai import ChatOpenAI
from tools import guest_info_tool, weather_info_tool, hub_stats_tool, search_tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import Tool

# Generate the chat interface, including the tools
# # Set up your GitHub token
GITHUB_TOKEN = ""

# Initialize LangChain's ChatOpenAI with your custom client
chat = ChatOpenAI(
    model_name="gpt-4o", 
    openai_api_key=GITHUB_TOKEN,
    openai_api_base="https://models.inference.ai.azure.com",
    verbose=True,
    temperature=0,
)
tools = [guest_info_tool, weather_info_tool, hub_stats_tool]
chat_with_tools = chat.bind_tools(tools)

# Generate the AgentState and Agent graph
class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

def assistant(state: AgentState):
    return {
        "messages": [chat_with_tools.invoke(state["messages"])],
    }

## The graph
builder = StateGraph(AgentState)

# Define nodes: these do the work
builder.add_node("assistant", assistant)
builder.add_node("tools", ToolNode(tools))

# Define edges: these determine how the control flow moves
builder.add_edge(START, "assistant")
builder.add_conditional_edges(
    "assistant",
    # If the latest message requires a tool, route to tools
    # Otherwise, provide a direct response
    tools_condition,
)
builder.add_edge("tools", "assistant")
alfred = builder.compile()


response = alfred.invoke({"messages": "Tell me about 'Lady Ada Lovelace'"})
print("\n eg1 \n")
print("⎊NOIR:")
print(response['messages'][-1].content)

print("\n eg2 \n")
response = alfred.invoke({"messages": "What's the weather like in Paris tonight? Will it be suitable for our fireworks display?"})

print("⎊NOIR:")
print(response['messages'][-1].content)

print("\n eg3 \n")
response = alfred.invoke({"messages": "One of our guests is from Qwen. What can you tell me about their most popular model?"})

print("⎊NOIR:")
print(response['messages'][-1].content)


print("\n eg4 \n")
response = alfred.invoke({"messages":"I need to speak with 'Dr. Nikola Tesla' about recent advancements in wireless energy. Can you help me prepare for this conversation?"})

print("⎊NOIR:")
print(response['messages'][-1].content)