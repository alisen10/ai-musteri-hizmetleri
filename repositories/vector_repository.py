def fetch_similar_chunks_from_db(conn,query_embedding_str, limit=3):
    """
    Verilen embedding ile veritabanından en benzer döküman parçalarını çeker.
    """
    cur = conn.cursor()
    cur.execute("""
        SELECT content
        FROM documents
        ORDER BY embedding <-> %s
        LIMIT %s;
    """, (query_embedding_str, limit))
    results = cur.fetchall()
    cur.close()
    conn.close()
    return [r[0] for r in results]