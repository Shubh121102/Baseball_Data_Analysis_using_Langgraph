from langchain_experimental.agents import create_pandas_dataframe_agent
from core.llm_client import LLMClient
import pandas as pd
from core.load_data import load_df

pitcher_stats = load_df()[0]
batting_stats = load_df()[1]
playoff_games = load_df()[2]
regular_games = load_df()[3]
team_stats = load_df()[4]
ws_games = load_df()[5]


print(team_stats.head())

# ======================================================
# Batting Agent

batting_agent = create_pandas_dataframe_agent(
    llm = LLMClient.llm,
    df = batting_stats,
    verbose = True,
    allow_dangerous_code = True,
    agent_executor_kwargs={"handle_parsing_errors": True}
)

# Picher Agent

pitcher_agent = create_pandas_dataframe_agent(
    llm = LLMClient.llm,
    df = pitcher_stats,
    verbose = True,
    allow_dangerous_code = True,
    agent_executor_kwargs={"handle_parsing_errors": True}
    )

# Playoff Games Agent

playoff_agent = create_pandas_dataframe_agent(
    llm = LLMClient.llm,
    df = playoff_games,
    verbose = True,
    allow_dangerous_code = True,
    agent_executor_kwargs={"handle_parsing_errors": True}
    )

# Regular Games Agent

regular_games_agent = create_pandas_dataframe_agent(
    llm = LLMClient.llm,
    df = regular_games,
    verbose = True,
    allow_dangerous_code = True,
    agent_executor_kwargs={"handle_parsing_errors": True}
    )

# Team Stats Agent

team_stats_agent = create_pandas_dataframe_agent(
    llm = LLMClient.llm,
    df = team_stats,
    verbose = True,
    allow_dangerous_code = True,
    agent_executor_kwargs={"handle_parsing_errors": True}
    )


# World Series Games Agent

ws_games_agent = create_pandas_dataframe_agent(
    llm = LLMClient.llm,
    df = ws_games,
    verbose = True,
    allow_dangerous_code = True,
    agent_executor_kwargs={"handle_parsing_errors": True}
    )