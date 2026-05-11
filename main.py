from nba_api.stats.endpoints import playercareerstats
from nba_api.stats.static import players

# Find a player
player = players.find_players_by_full_name("LeBron James")[0]
print(player)

# Get their career stats
career = playercareerstats.PlayerCareerStats(player_id=player['id'])
print(career.get_data_frames()[0])