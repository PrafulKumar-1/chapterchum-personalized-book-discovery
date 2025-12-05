import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from surprise import Dataset, Reader, SVD
from surprise.model_selection import train_test_split as surprise_train_test_split
from surprise import accuracy

# Synthetic Data (User Ratings and Book Features)
data = {
    'user_id': [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
    'book_id': [101, 102, 101, 103, 102, 104, 103, 105, 104, 105],
    'rating': [4, 5, 3, 4, 2, 5, 3, 5, 4, 3],
    'genre': ['Fiction', 'Mystery', 'Fiction', 'Thriller', 'Mystery', 'Sci-Fi', 'Thriller', 'Fantasy', 'Sci-Fi', 'Fantasy'],
    'emotion': ['Happy', 'Excited', 'Neutral', 'Suspenseful', 'Sad', 'Excited', 'Suspenseful', 'Happy', 'Neutral', 'Sad']
}

book_data = {
    'book_id': [101, 102, 103, 104, 105],
    'title': ['The Cat in the Hat', 'The Hound of the Baskervilles', 'The Girl with the Dragon Tattoo', 'Dune', 'Harry Potter'],
    'avg_rating': [3.5, 4.2, 3.8, 4.5, 4.0]
}

df = pd.DataFrame(data)
book_df = pd.DataFrame(book_data)

# Simple Collaborative Filtering using Surprise library
reader = Reader(rating_scale=(1, 5))
surprise_data = Dataset.load_from_df(df[['user_id', 'book_id', 'rating']], reader)
trainset, testset = surprise_train_test_split(surprise_data, test_size=0.25)

model = SVD()
model.fit(trainset)
predictions = model.test(testset)

# Evaluate the model
accuracy.rmse(predictions)

# Function to get book recommendations for a user
def get_recommendations(user_id, num_recommendations=3):
    user_ratings = df[df['user_id'] == user_id]
    rated_book_ids = user_ratings['book_id'].tolist()

    all_book_ids = book_df['book_id'].tolist()
    books_to_predict = [book_id for book_id in all_book_ids if book_id not in rated_book_ids]

    predictions = [model.predict(user_id, book_id) for book_id in books_to_predict]
    predictions.sort(key=lambda x: x.est, reverse=True)

    top_recommendations = predictions[:num_recommendations]
    recommended_book_ids = [pred.iid for pred in top_recommendations]

    recommended_books = book_df[book_df['book_id'].isin(recommended_book_ids)]
    return recommended_books

# Example usage: Get recommendations for user 1
user_id = 1
recommendations = get_recommendations(user_id)
print(f"Recommended books for user {user_id}:\n{recommendations}")

# Example: Analyze user's preferred genres
def analyze_user_preferences(user_id):
    user_data = df[df['user_id'] == user_id]
    genre_counts = user_data['genre'].value_counts()
    emotion_counts = user_data['emotion'].value_counts()
    return genre_counts, emotion_counts

genre_preferences, emotion_preferences = analyze_user_preferences(1)
print(f"\nUser 1 Genre Preferences:\n{genre_preferences}")
print(f"\nUser 1 Emotion Preferences:\n{emotion_preferences}")