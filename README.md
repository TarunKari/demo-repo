# Simple RAG Project

A minimal implementation of a **RAG (Retrieval-Augmented Generation)** system demonstrating the core concepts.

## What is RAG?

RAG combines two key components:
1. **Retrieval** - Finding relevant documents from a knowledge base
2. **Generation** - Creating responses based on retrieved information

## Project Structure

```
simple_rag.py    # Main implementation
README.md        # This file
```

## Components

The simple RAG system consists of three main components:

### 1. DocumentStore
- Stores documents in memory
- Each document has an ID, content, and indexed words

### 2. Retriever
- Uses keyword matching to find relevant documents
- Scores documents by number of matching words
- Returns top-k most relevant documents

### 3. Generator
- Takes retrieved context and query
- Generates a response using a simple template
- Combines information from retrieved documents

## Usage

### Run the demo:
```bash
python simple_rag.py
```

### Use in your code:
```python
from simple_rag import SimpleRAG

# Initialize
rag = SimpleRAG()

# Add documents
rag.add_document("doc1", "Python is a programming language.")
rag.add_document("doc2", "Machine learning uses data to learn patterns.")

# Query
answer = rag.query("What is Python?")
print(answer)
```

## How It Works

1. **Indexing**: Documents are added to the store and their words are indexed
2. **Retrieval**: When a query comes in, it's matched against document words
3. **Generation**: Retrieved documents are combined into a response

## Example Output

```
Question: What is Python?
Answer:
Based on the available information:

Python is a high-level programming language known for its simplicity and readability.

This should help answer your question: 'What is Python?'
```

## Extending This Project

To make this more advanced, you could:
- Replace keyword matching with vector embeddings (e.g., using sentence transformers)
- Use a real LLM for generation (e.g., GPT, Llama)
- Add persistent storage (database instead of in-memory)
- Implement chunking for large documents
- Add re-ranking for better retrieval quality

## License

Free to use and modify!
