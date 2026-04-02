import os

from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults

from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.messages.ai import AIMessage


def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):
    # Select LLM
    if provider == "Groq":
        llm = ChatGroq(model=llm_id)
    elif provider == "OpenAI":
        llm = ChatOpenAI(model=llm_id)
    else:
        raise ValueError("Invalid provider")

    # Tools
    tools = [TavilySearchResults(max_results=2)] if allow_search else []

    # Create agent (FIXED: no state_modifier)
    agent = create_react_agent(
        model=llm,
        tools=tools
    )

    # Proper message format (FIXED)
    state = {
        "messages": [
            SystemMessage(content=system_prompt if system_prompt else "You are a helpful AI assistant."),
            HumanMessage(content=query[0])
        ]
    }

    # Invoke agent
    response = agent.invoke(state)

    messages = response.get("messages")

    ai_messages = [
        m.content for m in messages if isinstance(m, AIMessage)
    ]

    return ai_messages[-1] if ai_messages else "No response generated."