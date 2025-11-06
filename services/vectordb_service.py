from sentence_transformers import SentenceTransformer
from repositories.vector_repository import fetch_similar_chunks_from_db

model = SentenceTransformer('all-MiniLM-L6-v2')

def get_similar_chunks(conn,query, limit=3):
    """
    Verilen query ile embedding oluşturur, 
    repositories üzerinden DB'den benzer içerikleri çeker.
    """
    query_embedding = model.encode(query)
    query_embedding_str = "[" + ",".join([str(x) for x in query_embedding]) + "]"
    return fetch_similar_chunks_from_db(conn,query_embedding_str, limit)


def get_document_chunks(conn,question):
    return "\n".join(get_similar_chunks(conn,question))

