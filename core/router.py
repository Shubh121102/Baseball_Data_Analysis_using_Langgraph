from src.schema.schema import *
from langchain_core.prompts import ChatPromptTemplate
from core.llm_client import LLMClient
from core.prompt_loader import load_prompt

def routing_node(state: State)-> State:
    "Use an LLM routing agent to smartly route the questions to the appropriate agent"

    prompt_cfg = load_prompt("routing")

    routing_prompt = ChatPromptTemplate.from_messages([
        ("system", prompt_cfg["system"]),
        ("user",prompt_cfg["user"])
    ])

    routing_chain = routing_prompt | LLMClient.llm

    try:
        response = routing_chain.invoke({"question": state["question"]})
        data_source = response.content.strip()

        valid_nodes = ["batting_node", "pitching_node", "playoff_node", "regular_games_node", "team_node", "ws_games_node"]

        if data_source not in valid_nodes:
            print(f"LLM returned invalid node '{data_source}', defaulting to ws_games_node")
            data_source = "ws_games_node"
        else:
            print(f"LLM routing to: {data_source}")
            
    except Exception as e:
        print(f"Error in LLM routing: {e}, defaulting to ws_games_node")
        data_source = "ws_games_node"

    return {
        "question": state["question"],
        "data_source": data_source,
        "answer" : ""
    }