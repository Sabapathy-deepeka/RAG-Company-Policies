from typing import List, Tuple

def chunker_page(pages: List[str], chunk_size: int = 800, overlap: int = 100) -> List[str]:
    chunk_text: List[str] = []
    full_text = "".join(pages)
    text_length = len(full_text)

    if text_length == 0:
        return chunk_text
    
    start=0
    while start < text_length:
        #Calculate end position
        end =  min(start + chunk_size, text_length)

        #Extract chunk
        chunk = full_text[start:end].strip() #Removed leading and trailing white spaces
        if chunk:
            chunk_text.append(chunk)

        #If reached the end of the text, break
        if end == text_length:
            break

        #Move start position forward with overlap
        start = end - overlap
        print(f"Created chunk from {start} to {end}")

    return chunk_text
    