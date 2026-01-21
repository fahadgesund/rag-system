"""
Document Retrieval and Question Answering System

A simple RAG implementation for answering questions based on a document corpus.
Uses keyword matching for retrieval and OpenAI for answer generation.
"""

from typing import List, Dict, Optional
import os


DOCUMENT_CORPUS = [
    {
        "id": "doc_001",
        "content": "Python is a high-level, interpreted programming language known for its simplicity and readability. It supports multiple programming paradigms including object-oriented, functional, and procedural programming. Python's extensive standard library and rich ecosystem of third-party packages make it suitable for web development, data science, automation, and more.",
        "metadata": {"source": "programming_guide.pdf", "section": "Languages", "page": 12}
    },
    {
        "id": "doc_002",
        "content": "FastAPI is a modern, high-performance web framework for building APIs with Python. It uses Python type hints for automatic request validation and documentation generation. FastAPI is built on top of Starlette for web routing and Pydantic for data validation, making it one of the fastest Python frameworks available.",
        "metadata": {"source": "web_frameworks.pdf", "section": "Python Frameworks", "page": 45}
    },
    {
        "id": "doc_003",
        "content": "Machine learning is a branch of artificial intelligence focused on building systems that learn from data. Instead of being explicitly programmed, ML models identify patterns and make decisions with minimal human intervention. Common applications include recommendation systems, image recognition, natural language processing, and predictive analytics.",
        "metadata": {"source": "ai_handbook.pdf", "section": "Machine Learning", "page": 78}
    },
    {
        "id": "doc_004",
        "content": "Docker containers package applications with all their dependencies into standardized units for software development. Unlike virtual machines, containers share the host OS kernel, making them lightweight and efficient. Docker enables consistent environments across development, testing, and production, solving the classic 'it works on my machine' problem.",
        "metadata": {"source": "devops_essentials.pdf", "section": "Containerization", "page": 134}
    },
    {
        "id": "doc_005",
        "content": "RESTful APIs follow REST architectural principles for designing networked applications. They use standard HTTP methods (GET, POST, PUT, DELETE) and are stateless, meaning each request contains all necessary information. REST APIs return data in formats like JSON or XML, making them language-agnostic and widely compatible.",
        "metadata": {"source": "api_design.pdf", "section": "REST Architecture", "page": 23}
    },
    {
        "id": "doc_006",
        "content": "Neural networks are computational models inspired by biological neural networks in animal brains. They consist of layers of interconnected nodes (neurons) that process information. Deep learning uses neural networks with many layers to learn hierarchical representations of data, enabling breakthroughs in computer vision, speech recognition, and natural language understanding.",
        "metadata": {"source": "ai_handbook.pdf", "section": "Deep Learning", "page": 156}
    },
    {
        "id": "doc_007",
        "content": "Git is a distributed version control system for tracking changes in source code during software development. Unlike centralized systems, every Git repository is a full backup with complete history. Git enables collaboration through features like branching, merging, and pull requests, making it the industry standard for version control.",
        "metadata": {"source": "development_tools.pdf", "section": "Version Control", "page": 8}
    },
    {
        "id": "doc_008",
        "content": "Microservices architecture structures applications as collections of loosely coupled, independently deployable services. Each microservice handles a specific business capability and can be developed, deployed, and scaled independently. This approach contrasts with monolithic architecture and offers benefits in scalability, flexibility, and team autonomy.",
        "metadata": {"source": "software_architecture.pdf", "section": "Design Patterns", "page": 201}
    },
    {
        "id": "doc_009",
        "content": "PostgreSQL is a powerful, open-source relational database system with over 30 years of development. It supports advanced data types, full-text search, JSON storage, and complex queries. PostgreSQL is known for its reliability, data integrity, and support for both SQL and NoSQL workloads, making it suitable for enterprise applications.",
        "metadata": {"source": "databases_guide.pdf", "section": "Relational Databases", "page": 67}
    },
    {
        "id": "doc_010",
        "content": "Kubernetes is an open-source container orchestration platform for automating deployment, scaling, and management of containerized applications. It handles scheduling containers across a cluster of machines, monitors their health, and automatically replaces failed instances. Kubernetes has become the de facto standard for container orchestration in cloud-native applications.",
        "metadata": {"source": "devops_essentials.pdf", "section": "Orchestration", "page": 178}
    },
    {
        "id": "doc_011",
        "content": "Async programming in Python allows handling multiple operations concurrently without threading. Using async/await syntax, developers can write non-blocking code that waits for I/O operations efficiently. The asyncio library provides the foundation for Python's asynchronous programming, making it ideal for I/O-bound applications like web servers and API clients.",
        "metadata": {"source": "programming_guide.pdf", "section": "Concurrency", "page": 89}
    },
    {
        "id": "doc_012",
        "content": "Redis is an in-memory data structure store used as a database, cache, and message broker. It supports data structures like strings, hashes, lists, sets, and sorted sets with atomic operations. Redis achieves high performance by keeping data in memory while optionally persisting to disk, making it popular for caching, session storage, and real-time analytics.",
        "metadata": {"source": "databases_guide.pdf", "section": "NoSQL Databases", "page": 112}
    },
    {
        "id": "doc_013",
        "content": "JWT (JSON Web Tokens) is a compact, URL-safe method for securely transmitting information between parties. A JWT contains encoded claims about a user and is digitally signed to verify authenticity. Commonly used for authentication and authorization, JWTs enable stateless authentication in distributed systems and microservices architectures.",
        "metadata": {"source": "security_handbook.pdf", "section": "Authentication", "page": 34}
    },
    {
        "id": "doc_014",
        "content": "GraphQL is a query language and runtime for APIs that gives clients precise control over requested data. Unlike REST where endpoints return fixed data structures, GraphQL lets clients specify exactly what fields they need. This reduces over-fetching and under-fetching of data, particularly beneficial for mobile applications and complex data requirements.",
        "metadata": {"source": "api_design.pdf", "section": "Query Languages", "page": 67}
    },
    {
        "id": "doc_015",
        "content": "CI/CD (Continuous Integration/Continuous Deployment) automates software delivery pipelines. CI merges code changes frequently and runs automated tests, while CD automatically deploys passing builds to production. This practice reduces integration problems, accelerates feedback loops, and enables rapid, reliable software releases with tools like Jenkins, GitLab CI, and GitHub Actions.",
        "metadata": {"source": "devops_essentials.pdf", "section": "Automation", "page": 223}
    }
]


def answer_question(question: str, openai_api_key: Optional[str] = None) -> Dict:
    """
    Answer a question using document retrieval and LLM generation.
    
    Args:
        question: The user's question to answer
        openai_api_key: Optional OpenAI API key (falls back to env var)
        
    Returns:
        Dictionary containing the answer and metadata
    """
    
    # Extract keywords from question for retrieval
    question_lower = question.lower()
    keywords = [word for word in question_lower.split() if len(word) > 3]
    
    # Retrieve relevant documents
    relevant_docs = []
    for doc in DOCUMENT_CORPUS:
        doc_content_lower = doc["content"].lower()
        # Check if any keyword appears in document
        for keyword in keywords:
            if keyword in doc_content_lower:
                relevant_docs.append(doc)
                break
    
    # If no documents found, use all documents as fallback
    if not relevant_docs:
        relevant_docs = DOCUMENT_CORPUS
    
    # Build context from retrieved documents
    context_parts = []
    for doc in relevant_docs:
        doc_text = f"Source: {doc['metadata']['source']}\n"
        doc_text += f"Content: {doc['content']}\n"
        context_parts.append(doc_text)
    
    full_context = "\n---\n".join(context_parts)
    
    # Construct prompt with context and question
    system_prompt = "You are a helpful AI assistant. Answer questions based on the provided context documents. If the context doesn't contain enough information, say so."
    
    user_prompt = f"""Context Documents:
{full_context}

Question: {question}

Please provide a detailed answer based on the context above."""
    
    # Call OpenAI API
    try:
        import openai
        
        # Set API key from parameter or environment
        api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        if api_key:
            openai.api_key = api_key
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        answer = response.choices[0].message.content
        
        return {
            "answer": answer,
            "documents_retrieved": len(relevant_docs),
            "sources": [doc["metadata"]["source"] for doc in relevant_docs]
        }
        
    except ImportError:
        # OpenAI library not installed
        return {
            "answer": "[Mock Response] OpenAI library not available. Install with: pip install openai",
            "documents_retrieved": len(relevant_docs),
            "sources": [doc["metadata"]["source"] for doc in relevant_docs]
        }
    
    except Exception as e:
        # Handle any other errors
        return {
            "answer": f"An error occurred: {str(e)}",
            "documents_retrieved": len(relevant_docs),
            "sources": []
        }


def batch_answer_questions(questions: List[str], openai_api_key: Optional[str] = None) -> List[Dict]:
    """
    Answer multiple questions in sequence.
    
    Args:
        questions: List of questions to answer
        openai_api_key: Optional OpenAI API key
        
    Returns:
        List of answer dictionaries
    """
    results = []
    for question in questions:
        try:
            result = answer_question(question, openai_api_key)
            results.append(result)
        except:
            results.append({
                "answer": "Failed to process question",
                "documents_retrieved": 0,
                "sources": []
            })
    
    return results


if __name__ == "__main__":
    print("=" * 70)
    print("Document Q&A System")
    print("=" * 70)
    
    # Example usage
    sample_questions = [
        "What is Python and what is it used for?",
        "How does Docker work?",
        "Explain machine learning"
    ]
    
    print("\nThis system retrieves relevant documents and uses them to answer questions.")
    print(f"\nDocument Corpus: {len(DOCUMENT_CORPUS)} documents loaded")
    print("\nExample Questions:")
    for i, q in enumerate(sample_questions, 1):
        print(f"  {i}. {q}")
    
    print("\n" + "=" * 70)
    print("\nUsage:")
    print("  from rag_system import answer_question")
    print("  result = answer_question('What is Python?', openai_api_key='your-key')")
    print("  print(result['answer'])")
    print("\n" + "=" * 70)
