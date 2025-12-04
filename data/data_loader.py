"""
Data loading utilities for the RAG Workshop
Provides functions to load complex documents and test questions from external files
"""

import json
import os
from typing import List, Dict, Any

def load_sample_documents(data_dir: str = "data") -> List[Dict[str, Any]]:
    """
    Load complex sample documents from JSON file
    
    Args:
        data_dir: Directory containing the data files (relative to current working directory)
    
    Returns:
        List of document dictionaries with id, title, and content
    """
    try:
        # Get the current working directory and construct path
        current_dir = os.getcwd()
        data_path = os.path.join(current_dir, data_dir, "complex_documents.json")
        
        # Check if file exists
        if not os.path.exists(data_path):
            print(f"❌ Data file not found at: {data_path}")
            print(f"Current working directory: {current_dir}")
            return []
        
        # Load documents from JSON file
        with open(data_path, 'r', encoding='utf-8') as file:
            documents = json.load(file)
        
        print(f"✅ Loaded {len(documents)} documents from {data_path}")
        return documents
        
    except FileNotFoundError:
        print(f"❌ Could not find complex_documents.json in {data_dir}/ directory")
        print("Please ensure the data file exists before running the workshop")
        return []
    except json.JSONDecodeError as e:
        print(f"❌ Error parsing JSON file: {e}")
        return []
    except Exception as e:
        print(f"❌ Unexpected error loading documents: {e}")
        return []

def get_complex_test_questions() -> List[str]:
    """
    Get a comprehensive set of test questions for evaluating RAG systems
    
    Returns:
        List of test questions covering different aspects and languages
    """
    return [
        "What are TechCorp's employee benefits and how do they compare across regions?",
        "What are the pricing details for CloudPlatform and AIStudio products?", 
        "How can customers contact support and what are the response time SLAs?",
        "What is TechCorp's financial performance in Q3 2024 by region?",
        "日本でのTechCorpの製品とサービスについて教えてください。(Tell me about TechCorp products and services in Japan)",
        "What compliance certifications does TechCorp maintain and what are the audit schedules?",
        "What is the company's remote work policy and what support is provided?",
        "Compare CloudPlatform pricing tiers and their features",
        "What are the security measures and incident response capabilities?",
        "How does TechCorp's performance management system work?"
    ]

def validate_document_structure(documents: List[Dict[str, Any]]) -> bool:
    """
    Validate that documents have the required structure for Azure AI Search
    
    Args:
        documents: List of document dictionaries to validate
    
    Returns:
        True if all documents are valid, False otherwise
    """
    required_fields = ["id", "title", "content"]
    
    for i, doc in enumerate(documents):
        for field in required_fields:
            if field not in doc:
                print(f"❌ Document {i} missing required field: {field}")
                return False
        
        # Check for empty content
        if not doc.get("content", "").strip():
            print(f"❌ Document {i} ({doc.get('id', 'unknown')}) has empty content")
            return False
    
    print(f"✅ All {len(documents)} documents passed validation")
    return True

def get_document_stats(documents: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Get statistics about the loaded documents
    
    Args:
        documents: List of document dictionaries
    
    Returns:
        Dictionary with document statistics
    """
    if not documents:
        return {"total_docs": 0, "total_chars": 0, "avg_doc_length": 0}
    
    total_chars = sum(len(doc.get("content", "")) for doc in documents)
    avg_length = total_chars / len(documents)
    
    # Count Japanese documents
    japanese_docs = sum(1 for doc in documents if "_jp" in doc.get("id", "") or "日本" in doc.get("content", ""))
    
    # Count documents with tables (contains |)
    table_docs = sum(1 for doc in documents if "|" in doc.get("content", ""))
    
    return {
        "total_docs": len(documents),
        "total_chars": total_chars,
        "avg_doc_length": avg_length,
        "japanese_docs": japanese_docs,
        "table_docs": table_docs,
        "languages": ["English", "Japanese"] if japanese_docs > 0 else ["English"]
    }

def print_data_summary(documents: List[Dict[str, Any]]) -> None:
    """
    Print a summary of the loaded documents
    
    Args:
        documents: List of document dictionaries
    """
    stats = get_document_stats(documents)
    
    print("\n📊 LOADED DATA SUMMARY")
    print("="*50)
    print(f"📄 Total Documents: {stats['total_docs']}")
    print(f"📝 Total Characters: {stats['total_chars']:,}")
    print(f"📏 Average Doc Length: {stats['avg_doc_length']:,.0f} characters")
    print(f"🌏 Languages: {', '.join(stats['languages'])}")
    print(f"🇯🇵 Japanese Documents: {stats['japanese_docs']}")
    print(f"📊 Documents with Tables: {stats['table_docs']}")
    
    print(f"\n📋 Document Types:")
    for doc in documents:
        doc_type = "🇯🇵" if "_jp" in doc.get("id", "") else "📊" if "|" in doc.get("content", "") else "📄"
        print(f"   {doc_type} {doc.get('title', 'Unknown Title')}")