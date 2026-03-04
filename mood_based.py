import pandas as pd

# Load dataset
movies = pd.read_csv("data/data.csv")

# Mood → keyword mapping
MOOD_MAP = {
    "happy": ["comedy", "family", "animation"],
    "sad": ["drama", "romance"],
    "excited": ["action", "adventure", "thriller"],
    "relaxed": ["fantasy", "animation"]
}

def mood_recommendation(mood, df=movies, top_n=5):

    mood = mood.lower()

    if mood not in MOOD_MAP:
        return "Mood not recognized"

    keywords = MOOD_MAP[mood]

    # Filter movies containing mood keywords
    filtered = df[df["combined"].str.contains(
        "|".join(keywords),
        case=False,
        na=False
    )]

    return filtered[["title"]].head(top_n)


# Test
if __name__ == "__main__":

    mood = input("Enter mood (happy/sad/excited/relaxed): ")

    results = mood_recommendation(mood)

    print("\nRecommended Movies:\n")
    print(results)