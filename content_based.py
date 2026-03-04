import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = pd.read_csv("data/data.csv")

tfidf_vectorizer = TfidfVectorizer(max_features=5000)
tfidf_matrix = tfidf_vectorizer.fit_transform(data['cleaned_text'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)


def recommend_movies(movie_name, cosine_sim=cosine_sim, df=data, top_n=5):
    # Find the index of the movie
    matches= df[df['title'].str.contains(movie_name, case=False, na=False)]
    if matches.empty:
        return "Movie not found in the dataset!"
    idx = matches.index[0]
    selected_movie = df.iloc[idx]['title']

    print("\nMatched Movie:", selected_movie)

    # Get similarity scores
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1]

    # Get movie indices
    movie_indices = [i[0] for i in sim_scores]

    # Return top n similar movies
    return df[['title']].iloc[movie_indices]



if __name__ == "__main__":

    movie = input("Enter movie name: ")

    recommendations = recommend_movies(movie)

    print("\nTop 5 Recommended Movies:\n")
    print(recommendations)