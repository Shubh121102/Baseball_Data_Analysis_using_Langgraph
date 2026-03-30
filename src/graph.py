from langgraph.graph import StateGraph, END
from core.router import routing_node
from src.nodes import *
from src.schema.schema import *

workflow = StateGraph(State)

workflow.add_node("route", routing_node)

workflow.add_node("batting_node", batting_node)
workflow.add_node("pitching_node", pitching_node)
workflow.add_node("playoff_node", playoff_node)
workflow.add_node("regular_games_node", regular_games_node)
workflow.add_node("team_node", team_node)
workflow.add_node("ws_games_node", ws_games_node)

workflow.set_entry_point("route")

workflow.add_conditional_edges("route",
                               lambda state: state["data_source"],
                               {
                                   "batting_node": "batting_node",
                                   "pitching_node": "pitching_node",
                                   "playoff_node": "playoff_node",
                                   "regular_games_node": "regular_games_node",
                                   "team_node": "team_node",
                                   "ws_games_node": "ws_games_node"
                               })

workflow.add_edge("batting_node",END)
workflow.add_edge("pitching_node",END)
workflow.add_edge("playoff_node",END)
workflow.add_edge("regular_games_node",END)
workflow.add_edge("team_node",END)
workflow.add_edge("ws_games_node",END)

GRAPH = workflow.compile()

def ask_question(question: str):
    state = {"question": question, "data_source": "", "answer": ""}
    print("\n" + "="*70)
    print("❓ Question:", question)
    print("="*70)

    result = GRAPH.invoke(state)

    print("\n" + "="*70)
    print("💡 ANSWER")
    print("="*70)
    print(result.get("answer", ""))
    print("="*70 + "\n")

    return result

result = ask_question("Which pitcher had the highest strikeout pitched?")
print(result["answer"]) 