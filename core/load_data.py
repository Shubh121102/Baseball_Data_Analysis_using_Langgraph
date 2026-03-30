import pandas as pd

def load_df():
    
    try:
        df1 = pd.read_csv("data/pitcher_stats.csv")
        df2 = pd.read_csv("data/player_batting_stats.csv")
        df3 = pd.read_csv("data/playoff_games.csv")
        df4 = pd.read_csv("data/regular_season_games.csv")
        df5 = pd.read_csv("data/team_stats.csv")
        df6 = pd.read_csv("data/world_series_games.csv")

    except Exception as e :
        return f"Error is: {e}"
    
    return df1, df2, df3, df4, df5, df6


