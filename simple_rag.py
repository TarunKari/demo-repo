"""
Simple RAG (Retrieval-Augmented Generation) Project
This is a minimal implementation demonstrating the core concepts of RAG.
"""

import re
from typing import List, Dict, Tuple


class SimpleDocumentStore:
    """A simple in-memory document store."""
    
    def __init__(self):
        self.documents = []
    
    def add_document(self, doc_id: str, content: str):
        """Add a document to the store."""
        self.documents.append({
            'id': doc_id,
            'content': content,
            'words': set(content.lower().split())
        })
    
    def get_all_documents(self) -> List[Dict]:
        """Return all documents."""
        return self.documents


class SimpleRetriever:
    """A simple keyword-based retriever."""
    
    def __init__(self, document_store: SimpleDocumentStore):
        self.document_store = document_store
    
    def retrieve(self, query: str, top_k: int = 2) -> List[Dict]:
        """Retrieve relevant documents based on keyword matching."""
        query_words = set(query.lower().split())
        
        # Score documents by number of matching words
        scored_docs = []
        for doc in self.document_store.get_all_documents():
            match_count = len(query_words.intersection(doc['words']))
            if match_count > 0:
                scored_docs.append((match_count, doc))
        
        # Sort by score (descending) and return top_k
        scored_docs.sort(reverse=True, key=lambda x: x[0])
        return [doc for _, doc in scored_docs[:top_k]]


class SimpleGenerator:
    """A simple template-based generator."""
    
    def generate(self, query: str, context_docs: List[Dict]) -> str:
        """Generate a response based on query and retrieved context."""
        if not context_docs:
            return "I don't have enough information to answer that question."
        
        # Combine contexts from retrieved documents
        contexts = [doc['content'] for doc in context_docs]
        combined_context = " ".join(contexts)
        
        # Simple template-based response
        response = f"Based on the available information:\n\n{combined_context}\n\nThis should help answer your question: '{query}'"
        return response


class SimpleRAG:
    """Main RAG system that combines document store, retriever, and generator."""
    
    def __init__(self):
        self.document_store = SimpleDocumentStore()
        self.retriever = SimpleRetriever(self.document_store)
        self.generator = SimpleGenerator()
    
    def add_document(self, doc_id: str, content: str):
        """Add a document to the RAG system."""
        self.document_store.add_document(doc_id, content)
    
    def query(self, question: str, top_k: int = 2) -> str:
        """Process a query through the RAG pipeline."""
        # Retrieve relevant documents
        relevant_docs = self.retriever.retrieve(question, top_k)
        
        # Generate response
        response = self.generator.generate(question, relevant_docs)
        
        return response


def main():
    """Demo the simple RAG system."""
    print("=" * 60)
    print("Simple RAG System Demo")
    print("=" * 60)
    
    # Initialize RAG system
    rag = SimpleRAG()
    
    # Add some sample documents
    print("\nAdding documents to the knowledge base...")
    rag.add_document("doc1", "Python is a high-level programming language known for its simplicity and readability.")
    rag.add_document("doc2", "Machine learning is a subset of artificial intelligence that enables systems to learn from data.")
    rag.add_document("doc3", "RAG stands for Retrieval-Augmented Generation, which combines retrieval and generation for better answers.")
    rag.add_document("doc4", "Natural Language Processing (NLP) helps computers understand and generate human language.")
    
    print(f"Added {len(rag.document_store.get_all_documents())} documents.")
    
    # Test queries
    test_queries = [
        "What is Python?",
        "Tell me about machine learning",
        "What does RAG mean?",
        "How do computers understand language?"
    ]
    
    print("\n" + "=" * 60)
    print("Testing Queries")
    print("=" * 60)
    
    for query in test_queries:
        print(f"\nQuestion: {query}")
        print("-" * 40)
        answer = rag.query(query)
        print(f"Answer:\n{answer}")
        print()
    
    print("=" * 60)
    print("Demo completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
