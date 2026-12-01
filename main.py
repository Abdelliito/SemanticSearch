
# University FAQs for our semantic search project

faqs = [
    {
        "id": "faq_1",
        "question": "How can I apply for university admission?",
        "answer": "Students can apply for admission through the university admission portal.",
        "category": "admission"
    },
    {
        "id": "faq_2",
        "question": "When should I submit my assignments?",
        "answer": "Assignments must be submitted before the deadline provided by the instructor.",
        "category": "academics"
    },
    {
        "id": "faq_3",
        "question": "How can I pay my university fees?",
        "answer": "Students can pay their fees through the university's online payment portal.",
        "category": "fees"
    },
    {
        "id": "faq_4",
        "question": "How can I apply for a scholarship?",
        "answer": "Students can apply for scholarships through the university's financial aid office.",
        "category": "financial_aid"
    },
    {
        "id": "faq_5",
        "question": "What are the library opening hours?",
        "answer": "The university library opens at 8 AM from Monday to Saturday.",
        "category": "library"
    },
    {
        "id": "faq_6",
        "question": "How can I reset my student account password?",
        "answer": "Students can reset their password through the university account recovery page.",
        "category": "accounts"
    },
    {
        "id": "faq_7",
        "question": "How do I register for courses?",
        "answer": "Students can register for courses through the university student portal.",
        "category": "registration"
    },
    {
        "id": "faq_8",
        "question": "How can I obtain my university transcript?",
        "answer": "Students can request their academic transcript from the university examination office.",
        "category": "examinations"
    }
]


# Display all FAQs
for faq in faqs:
    print(f"ID: {faq['id']}")
    print(f"Question: {faq['question']}")
    print(f"Answer: {faq['answer']}")
    print(f"Category: {faq['category']}")
    print("-" * 50)


from sentence_transformers import SentenceTransformer

# Load a pretrained embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Extract the questions from our FAQs
questions = [faq["question"] for faq in faqs]

# Generate embeddings for all questions
embeddings = model.encode(questions)

# Display the embeddings
for question, embedding in zip(questions, embeddings):
    print(f"\nQuestion: {question}")
    print(f"Embedding: {embedding}")
    print(f"Vector dimensions: {len(embedding)}")



import chromadb

# Create a local ChromaDB database
client = chromadb.PersistentClient(path="./chroma_db")

# Create a collection to store our university FAQs
collection = client.get_or_create_collection(
    name="university_faqs"
)

# Prepare the information for storage
ids = [faq["id"] for faq in faqs]

documents = [
    f"Question: {faq['question']}\nAnswer: {faq['answer']}"
    for faq in faqs
]

metadatas = [
    {"category": faq["category"]}
    for faq in faqs
]

# Store the FAQs and their embeddings in ChromaDB
collection.upsert(
    ids=ids,
    documents=documents,
    embeddings=embeddings.tolist(),
    metadatas=metadatas
)

print("\nAll FAQs have been stored in ChromaDB!")
print("Total records:", collection.count())



# Search the FAQ database

def search_faqs(query, number_of_results=3):

    # Convert the user's question into an embedding
    query_embedding = model.encode(query).tolist()

    # Search ChromaDB for similar vectors
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=number_of_results
    )

    # Display the search results
    print("\nSearch Results:")
    print("-" * 50)

    for document in results["documents"][0]:
        print(document)
        print("-" * 50)


# Take a question from the user
user_question = input("\nEnter your question: ")

# Perform the search
search_faqs(user_question)
