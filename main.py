import pandas as pd

# Sample dataset
data = {
    "Restaurant": ["Pizza Hut", "Dominos", "KFC", "Subway", "Burger King"],
    "Cuisine": ["Italian", "Italian", "Fast Food", "Healthy", "Fast Food"],
    "Rating": [4.2, 4.0, 3.8, 4.1, 3.9]
}

df = pd.DataFrame(data)

def recommend(cuisine):
    result = df[df["Cuisine"].str.lower() == cuisine.lower()]
    return result.sort_values(by="Rating", ascending=False)

print("Available cuisines: Italian, Fast Food, Healthy")
user_choice = input("Enter cuisine: ")

recommendations = recommend(user_choice)

print("\nRecommended Restaurants:\n")
print(recommendations)