# Document Q&A System

A Retrieval-Augmented Generation (RAG) system for answering questions based on a document corpus using OpenAI's language models.

## Overview

This system combines document retrieval with large language models to answer questions based on relevant context from a knowledge base.

## Features

- **Document Retrieval**: Keyword-based search across document corpus
- **Context Building**: Automatically constructs relevant context for questions
- **LLM Integration**: Uses OpenAI's GPT models for answer generation
- **Batch Processing**: Support for answering multiple questions
- **Flexible**: Works with or without API key (mock mode available)

## How It Works

The system follows a simple pipeline:
1. **Extract Keywords**: Tokenizes the user's question
2. **Retrieve Documents**: Finds relevant documents matching keywords
3. **Build Context**: Formats retrieved documents into context
4. **Generate Answer**: Calls OpenAI API with context and question

## Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key (optional for testing)

### Installation

```bash
# Clone or download the repository
cd rag

# Install dependencies
pip install openai

# (Optional) Set your OpenAI API key
export OPENAI_API_KEY='your-api-key-here'
```

### Basic Usage

```python
from rag_system import answer_question

# With API key
result = answer_question(
    "What is Python used for?",
    openai_api_key="sk-..."
)

print(result["answer"])
print(f"Retrieved {result['documents_retrieved']} documents")
print(f"Sources: {', '.join(result['sources'])}")
```

## Usage Examples

### Answer a Single Question

```python
from rag_system import answer_question

# Basic usage
result = answer_question("What is Docker?")

print(result["answer"])
# Output: Detailed explanation of Docker...

print(f"Documents used: {result['documents_retrieved']}")
print(f"Sources: {', '.join(result['sources'])}")
```

**Example Output:**
```python
{
    "answer": "Docker is a platform for developing, shipping, and running applications in containers...",
    "documents_retrieved": 3,
    "sources": ["devops_essentials.pdf", "docker_guide.txt", "containerization.pdf"]
}
```

### Batch Question Processing

```python
from rag_system import batch_answer_questions

questions = [
    "What is Python?",
    "How does Kubernetes work?",
    "Explain machine learning"
]

results = batch_answer_questions(questions, openai_api_key="sk-...")

for i, result in enumerate(results, 1):
    print(f"\nQuestion {i}: {questions[i-1]}")
    print(f"Answer: {result['answer'][:200]}...")
```

### Testing Without API Key

```python
# Mock mode - useful for development/testing
result = answer_question("What is FastAPI?")
# Returns: "[Mock Response] OpenAI library not available. Install with: pip install openai"
```

## Document Corpus

The system includes 15 pre-loaded documents covering various tech topics:

- Programming languages (Python, JavaScript)
- Frameworks (FastAPI, React)
- DevOps tools (Docker, Kubernetes)
- Databases (PostgreSQL, Redis)
- AI/ML concepts
- Architecture patterns

### Adding Your Own Documents

Modify `DOCUMENT_CORPUS` in `rag_system.py`:

```python
DOCUMENT_CORPUS = [
    {
        "id": "doc_001",
        "content": "Your document content here...",
        "metadata": {
            "source": "filename.pdf",
            "section": "Chapter 1",
            "page": 1
        }
    },
    # Add more documents...
]
```

## API Reference

### `answer_question(question, openai_api_key=None)`

Main function for answering questions.

**Parameters:**
- `question` (str): The question to answer
- `openai_api_key` (str, optional): OpenAI API key. Falls back to `OPENAI_API_KEY` environment variable

**Returns:**
- `dict`: Contains `answer`, `documents_retrieved`, and `sources`

### `batch_answer_questions(questions, openai_api_key=None)`

Process multiple questions in sequence.

**Parameters:**
- `questions` (List[str]): List of questions
- `openai_api_key` (str, optional): OpenAI API key

**Returns:**
- `List[dict]`: List of answer dictionaries

## Configuration

### Environment Variables

```bash
# Set OpenAI API key
export OPENAI_API_KEY='your-api-key'

# Or pass directly to functions
answer_question("Question?", openai_api_key="sk-...")
```

### Customization

You can customize the system prompt and behavior by modifying the `answer_question` function in `rag_system.py`.

## Running the Example

```bash
# Run the built-in example
python rag_system.py

# Output shows:
# - Document corpus size
# - Example questions
# - Usage instructions
```

## Requirements

- Python 3.8+
- openai library (`pip install openai`)

## Troubleshooting

### "OpenAI library not available"
```bash
pip install openai
```

### "Rate limit exceeded"
Check your OpenAI API quota and usage limits.

### "No documents found"
Verify the `DOCUMENT_CORPUS` is populated with documents.

## License

MIT License - Feel free to use and modify for your projects.

## Support

For questions or issues, please review the code documentation in `rag_system.py`.
