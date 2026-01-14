from django.db import models
from core.models import KnowledgeDoc, Business
from langchain_openai import OpenAIEmbeddings
import numpy as np

def ingest_knowledge(business_id, text):
    """
    Splits text, embeds it, and saves it to the database for a specific business.
    """
    business = Business.objects.get(id=business_id)
    embeddings = OpenAIEmbeddings()
    vector = embeddings.embed_query(text)
    
    KnowledgeDoc.objects.create(
        business=business,
        content=text,
        embedding=vector
    )

def search_knowledge(business_id, query, k=5):
    """
    Searches knowledge base for a specific business.
    Ensures tenant isolation by filtering by business_id.
    """
    embeddings = OpenAIEmbeddings()
    query_vector = embeddings.embed_query(query)
    
    # Using pgvector's L2 distance for similarity search
    results = KnowledgeDoc.objects.filter(business_id=business_id).order_by(
        models.expressions.RawSQL("embedding <-> %s", [query_vector])
    )[:k]
    
    return [doc.content for doc in results]
