from document_loader import (
    load_documents,
    split_documents
)

from vector_store import create_vector_store
from rag_chatbot import RAGChatbot


def main():

    print("=" * 45)
    print("       IntelliDocs AI Assistant")
    print("=" * 45)

    print("Loading documents...")

    documents = load_documents()

    if not documents:
        print("No readable PDF or TXT documents found.")
        print("Add files to the documents folder.")
        return

    print(f"Loaded {len(documents)} document sections.")

    chunks = split_documents(documents)

    if not chunks:
        print("No readable text chunks found.")
        return

    print(f"Created {len(chunks)} text chunks.")

    print("Creating vector store. Please wait...")

    vector_store = create_vector_store(chunks)

    bot = RAGChatbot(vector_store)

    print("IntelliDocs is ready!")
    print("Ask questions about your documents.")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:

            answer, sources = bot.ask(question)

            print("\nAI:", answer)

            if sources:
                print("\nRetrieved sources:")

                for source in sources:
                    print("-", source)

            print()

        except Exception as e:
            print("Unable to answer:", e)


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\nGoodbye!")

    except Exception as e:
        print("Application error:", e)