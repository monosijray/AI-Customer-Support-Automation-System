from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# ----------------------------------------
# Load Documents
# ----------------------------------------

from pathlib import Path

BASE_DIR = Path(__file__).parent

files = [
    BASE_DIR / "docs" / "company_policy.txt",
    BASE_DIR / "docs" / "pricing_guide.txt",
    BASE_DIR / "docs" / "technical_manual.txt",
    BASE_DIR / "docs" / "faq.txt"
]

documents = []

for file in files:
    loader = TextLoader(file)
    documents.extend(loader.load())


# ----------------------------------------
# Split Documents into Chunks
# ----------------------------------------

splitter = RecursiveCharacterTextSplitter(

    chunk_size=500,

    chunk_overlap=50

)

chunks = splitter.split_documents(documents)


# ----------------------------------------
# Create Embeddings
# ----------------------------------------

embeddings = HuggingFaceEmbeddings(

    model_name="sentence-transformers/all-MiniLM-L6-v2"

)


# ----------------------------------------
# Build Vector Store
# ----------------------------------------

vectorstore = FAISS.from_documents(

    chunks,

    embeddings

)


retriever = vectorstore.as_retriever(

    search_kwargs={"k": 4}

)


# ----------------------------------------
# Retrieval Function
# ----------------------------------------

def retrieve(query):
    docs = retriever.invoke(query)

    return [
        doc.page_content
        for doc in docs
    ]



# ----------------------------------------
# Testing
# ----------------------------------------

if __name__ == "__main__":

    query = "pricing plans"

    results = retrieve(query)

    print("\nRetrieved Documents:\n")

    for doc in results:

        print("--------------------------------")

        print(doc)

        print("--------------------------------")