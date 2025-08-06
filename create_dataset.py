import kaggle
import pandas as pd
import zipfile

kaggle.api.authenticate()
dataset = "jrobischon/wikipedia-movie-plots"
kaggle.api.dataset_download_files(dataset, path=".", unzip=False)

with zipfile.ZipFile("wikipedia-movie-plots.zip", "r") as zip_ref:
    zip_ref.extractall(".")

data = pd.read_csv("wiki_movie_plots_deduped.csv")
print(data.columns)
print(data[["Title", "Plot"]].head(10))
