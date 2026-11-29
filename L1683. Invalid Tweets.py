
import pandas as pd

def invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    result = tweets[tweets['content'].str.len() > 15]
    return result[['tweet_id']]


# Sample input
tweets = pd.DataFrame({
    'tweet_id': [1, 2],
    'content': ['Let us Code', 'More than fifteen chars are here!']
})

# Function call
output = invalid_tweets(tweets)

# Print output
print(output.to_string(index=False))
