from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

from config import (
    DOCUMENT_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


def load_documents():

    documents = []

    for file in DOCUMENT_DIR.iterdir():

        try:

            if file.suffix.lower() == ".pdf":

                reader = PdfReader(file)

                for page_number, page in enumerate(
                    reader.pages, start=1
                ):

                    text = page.extract_text() or ""

                    if text.strip():
                        documents.append(
                            Document(
                                page_content=text,
                                metadata={
                                    "source": file.name,
                                    "page": page_number
                                }
                            )
                        )

            elif file.suffix.lower() == ".txt":

                text = file.read_text(encoding="utf-8")

                if text.strip():
                    documents.append(
                        Document(
                            page_content=text,
                            metadata={
                                "source": file.name
                            }
                        )
                    )

        except Exception as e:
            print(f"Unable to read {file.name}: {e}")

    return documents


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    return splitter.split_documents(documents)