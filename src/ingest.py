import os

from dotenv import load_dotenv

from itertools import batched

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL")

DATABASE_URL = os.getenv("DATABASE_URL")
PG_VECTOR_COLLECTION_NAME = os.getenv("PG_VECTOR_COLLECTION_NAME")

BATCH_SIZE = 5

def ingest_pdf():
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load() 

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150)
    chunks = splitter.split_documents(documents)

    embeddings=OpenAIEmbeddings(
        model=OPENAI_EMBEDDING_MODEL,
        api_key=OPENAI_API_KEY)

    pg_vector = PGVector(
        embeddings=embeddings,
        connection=DATABASE_URL,
        collection_name=PG_VECTOR_COLLECTION_NAME,
        pre_delete_collection=True)

    for i, batch in enumerate(batched(chunks, BATCH_SIZE)):
        texts = [chunk.page_content for chunk in batch]
        vectors = embeddings.embed_documents(texts)
        metadatas = [chunk.metadata for chunk in batch]
        ids = [f"chunk-{i * BATCH_SIZE + j}" for j, _ in enumerate(batch)]

        pg_vector.add_embeddings(
            texts=texts,
            embeddings=vectors,
            metadatas=metadatas,
            ids=ids)


if __name__ == "__main__":
    ingest_pdf()