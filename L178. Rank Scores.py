
import pandas as pd

def order_scores(scores: pd.DataFrame) -> pd.DataFrame:

    scores["rank"] = scores["score"].rank(
        method="dense",
        ascending=False
    )

    result = scores.sort_values(
        by="score",
        ascending=False
    )

    return result[["score", "rank"]]


# Main function for VS Code testing
if __name__ == "__main__":

    data = {
        "id": [1, 2, 3, 4, 5, 6],
        "score": [3.50, 3.65, 4.00, 3.85, 4.00, 3.65]
    }

    scores = pd.DataFrame(data)

    result = order_scores(scores)

    print(result.to_string(index=False))
