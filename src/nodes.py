import src.agents
# from src.agents import *
from src.schema.schema import *

def batting_node(state: State):
    try:
        result = src.agents.batting_agent.invoke({"input": state["question"]})
        answer = result.get("output") or result.get("output_text") or str(result)
    except Exception as e:
        answer = {"Error querying batting stats": str(e)}
        print(f"Error occured: {answer}")

    return {
        "question": state["question"],
        "data_source": state["data_source"],
        "answer": answer
    }

def pitching_node(state: State):
    try:
        result = src.agents.pitcher_agent.invoke({"input": state["question"]})
        answer = result.get("output") or result.get("output_text") or str(result)
    except Exception as e:
        answer = {"Error querying pitcher stats": str(e)}
        print(f"Error occured: {answer}")

    return {
        "question": state["question"],
        "data_source": state["data_source"],
        "answer": answer
    }

def playoff_node(state: State):
    try:
        result = src.agents.playoff_agent.invoke({"input": state["question"]})
        answer = result.get("output") or result.get("output_text") or str(result)
    except Exception as e:
        answer = {"Error querying playoff stats": str(e)}
        print(f"Error occured: {answer}")

    return {
        "question": state["question"],
        "data_source": state["data_source"],
        "answer": answer
    }

def regular_games_node(state: State):
    try:
        result = src.agents.regular_games_agent.invoke({"input": state["question"]})
        answer = result.get("output") or result.get("output_text") or str(result)
    except Exception as e:
        answer = {"Error querying regular games stats": str(e)}
        print(f"Error occured: {answer}")

    return {
        "question": state["question"],
        "data_source": state["data_source"],
        "answer": answer
    }

def team_node(state: State):
    try:
        result = src.agents.team_stats_agent.invoke({"input": state["question"]})
        answer = result.get("output") or result.get("output_text") or str(result)
    except Exception as e:
        answer = {"Error querying team stats": str(e)}
        print(f"Error occured: {answer}")

    return {
        "question": state["question"],
        "data_source": state["data_source"],
        "answer": answer
    }

def ws_games_node(state: State):
    try:
        result = src.agents.ws_games_agent.invoke({"input": state["question"]})
        answer = result.get("output") or result.get("output_text") or str(result)
    except Exception as e:
        answer = {"Error querying world series games stats": str(e)}
        print(f"Error occured: {answer}")

    return {
        "question": state["question"],
        "data_source": state["data_source"],
        "answer": answer
    }


