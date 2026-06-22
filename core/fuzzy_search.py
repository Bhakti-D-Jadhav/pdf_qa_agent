from rapidfuzz import fuzz              # library used for fuzzy string match

def get_best_chunks(question, chunks, top_k=3):             # Return top 3 most relevent chunks
    """
    Find most relevant chunks using fuzzy matching
    """
    scored_chunks = []

    for chunk in chunks:                                    # loop through every chunk
        score = fuzz.partial_ratio(question.lower(), chunk.lower())
        scored_chunks.append((chunk, score))

    scored_chunks.sort(key=lambda x: x[1], reverse=True)            #This sorts based on scores

    return [chunk for chunk, score in scored_chunks[:top_k]]       # returns top matching chunks