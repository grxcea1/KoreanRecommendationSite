
# recommendation logic re-written in py 
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load the CSV file
new_table = pd.read_csv('new_table.csv')

# Ensure 'total' column contains text data
data = new_table['total']

# Initialize CountVectorizer
cv = CountVectorizer(max_features=3422, stop_words='english')

# Fit the CountVectorizer to the text data
vector = cv.fit_transform(data).toarray()

# Add the vector to the DataFrame as a new column
new_table['vector'] = list(vector)

# Calculate cosine similarity
similarity = cosine_similarity(vector)

def recommend(kdrama):
    try:
        # Get the index of the requested K-Drama
        index = new_table[new_table['Name'] == kdrama].index[0]
    except IndexError:
        return ["K-Drama not found in the database."]
    
    # Get the distances (similarity scores) for the requested K-Drama
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    # Prepare the list of recommended K-Dramas
    recommendations = []

    # Loop through the top 5 recommended K-Dramas
    for i in distances[1:6]:
        recommendations.append(new_table.iloc[i[0]]['Name'])
    
    return recommendations
