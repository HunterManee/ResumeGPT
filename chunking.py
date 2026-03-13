from langchain_text_splitters  import RecursiveCharacterTextSplitter

def chunk_text(text):
    '''
    splitting large text into smaller pieces
    use before embedding information
    '''
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500, #maximum size for each chunk
        chunk_overlap=50 #Chunks will overlap slightly
        #prevents important information being split
    )
    chunks = splitter.split_text(text) #long string into a list of chunks
    return chunks