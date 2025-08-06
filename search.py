import streamlit as st
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

# Initializing the Qdrant client
client = QdrantClient(host="localhost", port=6333)

# Initializing the embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

collection_name = "movie_plots"

st.title("Movie Plot Semantic Search")

query = st.text_input("Enter a search query to find related movie plots:")

if query:
    # Generating embedding for the user's query
    query_embedding = model.encode(query).tolist()

    # Performing the search in the Qdrant vector database
    try:
        search_results = client.search(
            collection_name=collection_name,
            query_vector=query_embedding,
            limit=5
        )

        # Displaying search results
        if search_results:
            for hit in search_results:
                st.subheader(f"Title: {hit.payload['Title']}")
                st.write(f"Text for Embedding: {hit.payload.get('text_for_embedding', 'No text available')}")
                st.write(f"Score: {hit.score}")
                st.write("---")
        else:
            st.write("No results found.")

    except Exception as e:
        st.write("Failed to search in Qdrant. Error:", e)
