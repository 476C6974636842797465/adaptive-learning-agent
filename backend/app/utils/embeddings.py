"""Utilities for content embeddings and similarity search."""
from langchain_openai import OpenAIEmbeddings
from app.config import get_settings
import numpy as np

async def get_embeddings(texts: list[str]) -> list[list[float]]:
    settings = get_settings()
    embeddings = OpenAIEmbeddings(api_key=settings.openai_api_key)
    return await embeddings.aembed_documents(texts)

def cosine_similarity(a: list[float], b: list[float]) -> float:
    a_arr, b_arr = np.array(a), np.array(b)
    return float(np.dot(a_arr, b_arr) / (np.linalg.norm(a_arr) * np.linalg.norm(b_arr)))
