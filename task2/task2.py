from docling.document_converter import DocumentConverter 
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_community.vectorstores import FAISS

source = "./task2_data.pdf"
converter = DocumentConverter()
result = converter.convert(source)
text = result.document.export_to_markdown()

chunks =[]
chunk_size=200
overlap=50

start = 0
while start<len(text):
    end=start+chunk_size
    chunk=text[start:end].strip()
    if chunk:
        chunks.append(chunk)
    start = end - overlap
model = "intfloat/e5-small-v2"
emb_model = HuggingFaceBgeEmbeddings(model_name = model)

vector_store = FAISS.from_texts(texts= chunks , embedding = model)

query = "What is"

top_k = 3
results = vector_store.similarity_search(query,k = top_k)

retrived_chunks = [doc[0].page_content for doc in results]
scores = [float(doc[1]) for doc in results]

output = {"chunks": retrived_chunks,"scores": scores}
print(output)
