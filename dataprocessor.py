from pdfreader import read_pdf
from chunker import chunk_pages
from embedded import embed_chunks
from vectorstore import SimpleVectorDB
from chathistory import init_db, save_message, get_history, clear_history
from groq import Groq
from dotenv import load_dotenv
import os
import uuid

load_dotenv()
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

pdf_path = "./resources/ulavi_datast.pdf"



def get_answer(question, context_chunks, chat_history):
    context = "\n\n".join([chunk for score, chunk in context_chunks])

    messages = [
        {
            "role": "system",
            "content": """You are a helpful assistant for Ulavi Tech. 
Answer only using the context provided. 
If the answer is not in the context, say 'I dont have that information.'"""
        }
    ]

    # ✅ Add previous chat history so bot remembers
    for chat in chat_history:
        messages.append({
            "role": "user" if chat["role"] == "user" else "assistant",
            "content": chat["message"]
        })

    # ✅ Add current question with context
    messages.append({
        "role": "user",
        "content": f"Context:\n{context}\n\nQuestion: {question}"
    })

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )
    return response.choices[0].message.content

def run():
    # ✅ Initialize SQLite database
    init_db()

    db = SimpleVectorDB()

    # ✅ Load PDF and store chunks
    pages = read_pdf(pdf_path)
    chunks = chunk_pages(pages, chunk_size=900, chunk_overlap=150)
    embeddings = embed_chunks(chunks)

    for chunk, embedding in zip(chunks, embeddings):
        db.add(chunk, embedding)
    print("✅ All chunks stored in vector DB!")

    # ✅ Unique session ID for this conversation
    session_id = str(uuid.uuid4())
    print(f"Session ID: {session_id}")
    print("\nChatbot is ready! Type 'exit' to quit or 'clear' to clear history.\n")

    while True:
        query = input("Ask something: ")

        if query.lower() == "exit":
            print("Goodbye!")
            break

        # ✅ Clear history command
        if query.lower() == "clear":
            clear_history(session_id)
            continue

        # ✅ Get previous chat history from SQLite
        chat_history = get_history(session_id)

        query_embedding = embed_chunks([query])[0]
        results = db.search(query_embedding)

        answer = get_answer(query, results, chat_history)

        # ✅ Save question and answer to SQLite
        save_message(session_id, "user", query)
        save_message(session_id, "bot", answer)

        print(f"\nAnswer: {answer}")
        print("\n-----------------\n")

if __name__ == "__main__":
    run()