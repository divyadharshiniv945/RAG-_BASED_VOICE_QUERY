from typing import List ,Tuple
def chunk_pages(pages:list[str],chunk_size: int=900,chunk_overlap:int=150)->List[str]:
    chunks:List[str]=[]
    full_text=" ".join(pages)
    text_length=len(full_text)
    if text_length==0:
        return chunks
    start=0
    while start<text_length:
        # calculate the end position
        end=min(start + chunk_size, text_length)
        # extract chunk
        chunk =full_text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        # if this was the last chunk (we reached end),break
        if end >=text_length:
            break
        # calculate the next starting position
        start=end - chunk_overlap
        print("starting new chunk from index :",start)


    return chunks
    
