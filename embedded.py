
from dotenv import load_dotenv
import os
from typing import List
# load environment variables from .env file
load_dotenv()
# initialize openai client
from sentence_transformers import SentenceTransformer
from typing import List

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_chunks(chunks: List[str]) -> List[List[float]]:

    embeddings = model.encode(chunks).tolist()

    return embeddings