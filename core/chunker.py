def chunk_text(text, size=150):             # Each chunk can contain upto 300 words
    """
    Split text into small chunks for processing
    """
    words = text.split()                    # breaks text into individual words
    chunks = []                             # This will store all chunks

    for i in range(0, len(words), size):        # starts loop here
        chunk = " ".join(words[i:i + size])
        chunks.append(chunk)

    return chunks