from httpx import RequestError
from sentence_transformers import SentenceTransformer
import pandas as pd
from tqdm.auto import tqdm
from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance

# Loading the cleaned dataset
data = pd.read_csv("cleaned_movie_plots.csv")

# Initializing the embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Generating embeddings
print("Generating embeddings...")
embeddings = [model.encode(text, show_progress_bar=False) for text in tqdm(data['text_for_embedding'])]

# Initializing Qdrant client
client = QdrantClient(host="localhost", port=6333)

# Creating a collection in Qdrant
collection_name = "movie_plots"
vector_dim = model.get_sentence_embedding_dimension()
print(f"Creating collection '{collection_name}' with vector dimension {vector_dim}...")
try:
    client.recreate_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=vector_dim, distance=Distance.COSINE),
    )
    print(f"Collection '{collection_name}' created successfully.")
except RequestError as e:
    print(f"Failed to create/recreate collection '{collection_name}'. Error: {e}")

# Storing embeddings in Qdrant
print("Storing embeddings in Qdrant...")
try:
    for idx, embedding in enumerate(embeddings):
        client.upsert(
            collection_name=collection_name,
            points=[{
                "id": idx,
                "vector": embedding.tolist(),
                "payload": data.iloc[idx].to_dict()
            }]
        )
    print("Data stored successfully.")
except RequestError as e:
    print(f"Failed to store data in Qdrant. Error: {e}")
