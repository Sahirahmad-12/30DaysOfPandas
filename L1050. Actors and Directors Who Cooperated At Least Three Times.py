
import pandas as pd

data = {
    'actor_id': [1, 1, 1, 1, 1, 2, 2],
    'director_id': [1, 1, 1, 2, 2, 1, 1],
    'timestamp': [0, 1, 2, 3, 4, 5, 6]
}

actor_director = pd.DataFrame(data)

def actors_and_directors(actor_director):

    result = (
        actor_director
        .groupby(['actor_id', 'director_id'])
        .size()
        .reset_index(name='count')
    )

    result = result[result['count'] >= 3]

    return result[['actor_id', 'director_id']]


answer = actors_and_directors(actor_director)

print(answer)
