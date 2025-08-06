import pandas as pd
import re


def clean_text(text):
    # Removing HTML tags and unwanted characters from text
    clean = re.compile('<.*?>')
    return re.sub(clean, '', text).strip()


# Loading the dataset
data = pd.read_csv("wiki_movie_plots_deduped.csv")

# Ensuring there are no missing values in 'Title' and 'Plot'
data.dropna(subset=['Title', 'Plot'], inplace=True)

# Cleaning the 'Plot' column
data['Plot'] = data['Plot'].apply(clean_text)

# Taking only the first 100 records after cleaning and filtering
data = data.iloc[:100]

# Concatenating 'Title' and 'Plot' for embedding
data['text_for_embedding'] = data['Title'] + " " + data['Plot']

# Saving the cleaned and filtered data
data[['Title', 'text_for_embedding']].to_csv("cleaned_movie_plots.csv", index=False)

print("Cleaned data saved to 'cleaned_movie_plots.csv'.")
