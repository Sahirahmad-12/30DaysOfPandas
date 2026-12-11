
import pandas as pd

# Input data
activity = pd.DataFrame({
    'player_id': [1, 1, 2, 3, 3],
    'device_id': [2, 2, 3, 1, 4],
    'event_date': [
        '2016-03-01',
        '2016-05-02',
        '2017-06-25',
        '2016-03-02',
        '2018-07-03'
    ],
    'games_played': [5, 6, 1, 0, 5]
})

# Convert event_date into datetime
activity['event_date'] = pd.to_datetime(activity['event_date'])

# Find first login date of each player
def game_analysis(activity: pd.DataFrame) -> pd.DataFrame:
    result = activity.groupby('player_id')['event_date'].min().reset_index()

    result = result.rename(columns={'event_date': 'first_login'})

    return result

# Display output
print(game_analysis(activity))
