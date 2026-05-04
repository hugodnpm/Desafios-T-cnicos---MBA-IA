import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()
PDF_PATH = os.getenv("PDF_PATH")


def ingest_pdf():
    loader = PyPDFLoader(PDF_PATH)
    docs = loader.load()
    splits = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=["\n\n", "\n"],
        add_start_index=False
    ).split_documents(docs)

    HEADER = "Dados de empresas. Colunas: Nome da empresa | Faturamento (R$) | Ano de fundação.\n\n"

    if not splits:
        raise SystemExit(0)

    enriched = [
        Document(
            page_content=HEADER + d.page_content,
            metadata={
                "source": d.metadata.get("source", ""),
                "page": d.metadata.get("page", 0),
                "chunk_index": i,
                "content_type": "tabela_empresas",
            }
        )
        for i, d in enumerate(splits)
    ]

    ids = [f"doc-{i}" for i in range(len(enriched))]

    embeddings = GoogleGenerativeAIEmbeddings(model=os.getenv(
        "GOOGLE_EMBEDDING_MODEL"))

    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PG_VECTOR_COLLECTION_NAME"),
        connection=os.getenv("DATABASE_URL"),
        use_jsonb=True,
    )

    store.add_documents(documents=enriched, ids=ids)


if __name__ == "__main__":
    ingest_pdf()
