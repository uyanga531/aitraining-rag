# 🔧 RAG Workshop Exercise Guide
## Detailed Implementation Tasks with Code Snippets

This guide provides specific code snippets and implementation details for each exercise in the RAG Workshop. Use these as starting points and fill in the missing functionality.

---

## 🛠️ Phase 1: Environment Setup & Data Analysis

### Exercise 1.1: Environment Configuration

#### Task 1.1.1: Configure Azure Services
```python
# TODO: Complete the AzureConfig class
class AzureConfig:
    def __init__(self):
        # TODO: Load these from environment variables or config file
        self.openai_endpoint = "YOUR_OPENAI_ENDPOINT"
        self.openai_key = "YOUR_OPENAI_KEY"
        self.openai_api_version = "2024-02-15-preview"
        self.deployment_name = "YOUR_DEPLOYMENT_NAME"
        
        self.search_endpoint = "YOUR_SEARCH_ENDPOINT"
        self.search_key = "YOUR_SEARCH_KEY"
        self.search_index = "YOUR_INDEX_NAME"
```

#### Task 1.1.2: Package Installation Check
```python
# TODO: Complete the package verification function
def verify_packages():
    required_packages = {
        'azure-search-documents': '11.4.0',
        'openai': '1.10.0',
        # TODO: Add other required packages
    }
    
    missing_packages = []
    for package, version in required_packages.items():
        try:
            # TODO: Check if package is installed and meets version requirement
            pass
        except ImportError:
            # TODO: Handle missing packages
            pass
    
    return missing_packages
```

### Exercise 1.2: Data Exploration

#### Task 1.2.1: Load Sample Documents
```python
# TODO: Complete the document loader
def load_sample_documents():
    """Load complex documents from JSON file"""
    data_path = os.path.join("data", "complex_documents.json")
    
    try:
        # TODO: Read and parse JSON file
        # TODO: Validate document structure
        # TODO: Return list of documents
        pass
    except FileNotFoundError:
        # TODO: Handle missing data file
        pass
    except json.JSONDecodeError:
        # TODO: Handle malformed JSON
        pass
```

#### Task 1.2.2: Use Data Loader Utilities
```python
# TODO: Import and use the data loader utilities
from data.data_loader import load_sample_documents, validate_document_structure, get_complex_test_questions

# TODO: Load documents using the utility function
documents = load_sample_documents()

# TODO: Validate document structure
for doc in documents:
    # TODO: Use validate_document_structure function
    pass

# TODO: Get test questions for evaluation
test_questions = get_complex_test_questions()
```

#### Task 1.2.3: Analyze Document Complexity
```python
# TODO: Complete the analysis function
def analyze_document_complexity(documents):
    """Analyze what makes the dataset complex"""
    stats = {
        'total_documents': len(documents),
        'languages_detected': set(),
        'has_tables': 0,
        'avg_length': 0
    }
    
    for doc in documents:
        # TODO: Detect languages in document content
        # TODO: Check for table structures (|, rows, columns)
        # TODO: Calculate average document length
        pass
    
    return stats
```

---

## 🔍 Phase 2: Basic RAG Implementation

### Exercise 2.1: Build Basic RAG System

#### Task 2.1.1: Implement Basic Search
```python
class BasicRAG:
    def __init__(self, search_client, openai_client):
        self.search_client = search_client
        self.openai_client = openai_client
    
    def search_documents(self, query: str, top_k: int = 3) -> List[Dict]:
        """TODO: Implement simple keyword search"""
        try:
            # TODO: Use Azure Search simple query
            # Hint: Use search_text parameter
            results = self.search_client.search(
                search_text=query,
                # TODO: Add appropriate parameters
            )
            
            # TODO: Extract and format results
            documents = []
            for result in results:
                # TODO: Extract relevant fields
                pass
            
            return documents
        except Exception as e:
            # TODO: Handle search errors
            return []
```

#### Task 2.1.2: Implement Basic Generation
```python
    def generate_response(self, query: str, documents: List[Dict]) -> str:
        """TODO: Generate response using retrieved documents"""
        
        # TODO: Create context from retrieved documents
        context = ""
        for doc in documents:
            # TODO: Format document content for context
            pass
        
        # TODO: Create prompt template
        prompt = f"""
        Based on the following context, answer the question.        
        Context: {context}
        Question: {query}
        Answer:"""
        try:
            # TODO: Call OpenAI API
            response = self.openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                # TODO: Add appropriate parameters (temperature, max_tokens)
            )
            
            # TODO: Extract and return response text
            return response.choices[0].message.content
        except Exception as e:
            # TODO: Handle generation errors
            return f"Error generating response: {str(e)}"
```

### Exercise 2.2: Performance Analysis

#### Task 2.2.1: Implement Testing Framework
```python
# TODO: Complete the test function
def test_rag_system(rag_system, test_questions):
    """Test RAG system with multiple questions"""
    results = []
    
    for question in test_questions:
        start_time = time.time()
        
        # TODO: Get response from RAG system
        # TODO: Measure response time
        # TODO: Evaluate response quality (you define the criteria)
        
        result = {
            'question': question,
            'response': response,
            'response_time': response_time,
            'documents_found': len(documents),
            # TODO: Add quality metrics
        }
        results.append(result)
    
    return results
```

#### Task 2.2.2: Calculate Performance Metrics
```python
# TODO: Complete the metrics calculation
def calculate_performance_metrics(test_results):
    """Calculate comprehensive performance metrics"""
    metrics = {
        'total_questions': len(test_results),
        'avg_response_time': 0,
        'success_rate': 0,
        # TODO: Add more metrics
    }
    
    for result in test_results:
        # TODO: Calculate average response time
        # TODO: Determine success criteria and calculate success rate
        # TODO: Add other relevant metrics
        pass
    
    return metrics
```

---

## 🚀 Phase 3: Advanced RAG Development

### Exercise 3.1: Implement Hybrid Search

#### Task 3.1.1: Add Semantic Search
```python
class AdvancedRAG:
    def __init__(self, search_client, openai_client):
        self.search_client = search_client
        self.openai_client = openai_client
    
    def semantic_search(self, query: str, top_k: int = 5) -> List[Dict]:
        """TODO: Implement semantic search with Azure AI Search"""
        try:
            results = self.search_client.search(
                search_text=query,
                # TODO: Add semantic configuration
                # Hint: Use query_type="semantic"
                query_type="semantic",
                semantic_configuration_name="default",
                # TODO: Add other semantic parameters
            )
            
            # TODO: Process semantic search results
            documents = []
            for result in results:
                # TODO: Extract semantic captions and answers if available
                # TODO: Include relevance scores
                pass
            
            return documents
        except Exception as e:
            # TODO: Handle semantic search errors
            return []
```

#### Task 3.1.2: Implement Hybrid Scoring
```python
    def hybrid_search(self, query: str, top_k: int = 5) -> List[Dict]:
        """TODO: Combine semantic and keyword search results"""
        
        # TODO: Get results from both search methods
        semantic_results = self.semantic_search(query, top_k * 2)
        # TODO: Implement keyword_search method (similar to BasicRAG.search_documents)
        keyword_results = self.keyword_search(query, top_k * 2)
        
        # TODO: Implement hybrid scoring algorithm
        # Hint: Combine scores using weights
        combined_results = {}
        
        for doc in semantic_results:
            doc_id = doc['id']
            # TODO: Add semantic score with weight
            pass
        
        for doc in keyword_results:
            doc_id = doc['id']
            # TODO: Add keyword score with weight
            # TODO: Handle documents that appear in both results
            pass
        
        # TODO: Sort by combined score and return top_k
        return sorted_results[:top_k]
```

### Exercise 3.2: Advanced Features

#### Task 3.2.1: Query Expansion
```python
    def expand_query(self, original_query: str) -> List[str]:
        """TODO: Generate expanded queries for better search coverage"""
        
        expansion_prompt = f"""
        Generate 2-3 alternative phrasings for this search query to improve retrieval:
        
        Original: {original_query}
        
        Alternatives (one per line):"""
        
        try:
            # TODO: Call OpenAI to generate query variations
            response = self.openai_client.chat.completions.create(
                # TODO: Configure for query expansion task
            )
            
            # TODO: Parse response and return list of expanded queries
            expanded_queries = [original_query]  # Always include original
            # TODO: Add parsed alternatives
            
            return expanded_queries
        except Exception as e:
            # TODO: Handle expansion errors
            return [original_query]
```

#### Task 3.2.2: Document Reranking
```python
    def rerank_documents(self, query: str, documents: List[Dict]) -> List[Dict]:
        """TODO: Rerank documents based on relevance to query"""
        
        if len(documents) <= 1:
            return documents
        
        # TODO: Create reranking prompt
        rerank_prompt = f"""
        Rank these documents by relevance to the query: "{query}"
        
        Documents:
        """
        
        for i, doc in enumerate(documents):
            # TODO: Add document content to prompt
            pass
        
        # TODO: Add instructions for ranking format
        rerank_prompt += "\nReturn only the document numbers in order of relevance (most relevant first): "
        
        try:
            # TODO: Get reranking from OpenAI
            # TODO: Parse ranking response
            # TODO: Reorder documents based on ranking
            pass
        except Exception as e:
            # TODO: Handle reranking errors (return original order)
            return documents
```

#### Task 3.2.3: Multilingual Support
```python
    def detect_language(self, text: str) -> str:
        """TODO: Detect language of input text"""
        
        # Simple heuristic-based detection
        japanese_chars = sum(1 for char in text if '\u3040' <= char <= '\u30ff' or '\u4e00' <= char <= '\u9faf')
        total_chars = len([c for c in text if c.isalpha()])
        
        if total_chars > 0:
            japanese_ratio = japanese_chars / total_chars
            # TODO: Set appropriate threshold for Japanese detection
            if japanese_ratio > 0.1:  # Adjust threshold as needed
                return 'japanese'
        
        return 'english'
    
    def multilingual_search(self, query: str, top_k: int = 5) -> List[Dict]:
        """TODO: Perform language-aware search"""
        
        detected_language = self.detect_language(query)
        
        # TODO: Adjust search strategy based on language
        if detected_language == 'japanese':
            # TODO: Use different search parameters for Japanese
            # Hint: Consider different analyzers or query modifications
            pass
        else:
            # TODO: Use standard search for English
            pass
        
        return self.hybrid_search(query, top_k)
```


```

---

## 📊 Phase 4: Evaluation & Comparison

### Exercise 4.1: Comprehensive Testing

#### Task 4.1.1: Side-by-Side Comparison
```python
# TODO: Complete the comparison function
def compare_rag_systems(basic_rag, advanced_rag, test_questions):
    """Compare two RAG systems side by side"""
    
    comparison_results = []
    
    for question in test_questions:
        # TODO: Test both systems with the same question
        basic_result = test_single_question(basic_rag, question)
        advanced_result = test_single_question(advanced_rag, question)
        
        # TODO: Calculate improvement metrics
        comparison = {
            'question': question,
            'basic_response': basic_result['response'],
            'advanced_response': advanced_result['response'],
            # TODO: Add comparative metrics
            'time_improvement': 0,  # Calculate improvement
            'quality_improvement': 0,  # Define and calculate
        }
        
        comparison_results.append(comparison)
    
    return comparison_results
```

#### Task 4.1.2: Calculate Improvement Metrics
```python
# TODO: Complete the improvement analysis
def analyze_improvements(comparison_results):
    """Analyze overall improvements between systems"""
    
    metrics = {
        'total_tests': len(comparison_results),
        'accuracy_improvement': 0,
        'speed_improvement': 0,
        'questions_improved': 0,
    }
    
    for result in comparison_results:
        # TODO: Define criteria for "improved" responses
        # TODO: Calculate accuracy improvement
        # TODO: Calculate speed improvement
        # TODO: Count questions where advanced system performed better
        pass
    
    return metrics
```

### Exercise 4.2: Failure Analysis

#### Task 4.2.1: Identify Failure Patterns
```python
# TODO: Complete the failure analysis
def analyze_failures(test_results, threshold_score=0.7):
    """Identify patterns in system failures"""
    
    failures = []
    failure_patterns = {
        'multilingual_issues': 0,
        'table_data_issues': 0,
        'context_length_issues': 0,
        'search_accuracy_issues': 0,
    }
    
    for result in test_results:
        # TODO: Define failure criteria
        if result['quality_score'] < threshold_score:
            failures.append(result)
            
            # TODO: Categorize failure type
            # TODO: Analyze question/response to identify pattern
            pass
    
    return failures, failure_patterns
```

---

## 🎯 Phase 5: Production Readiness

### Exercise 5.1: Production Gap Analysis

#### Task 5.1.1: Identify Production Requirements
```python
# TODO: Complete the production analysis
def analyze_production_gaps(current_accuracy=0.78, target_accuracy=0.90):
    """Analyze what's needed for production deployment"""
    
    production_requirements = {
        'accuracy_gap': target_accuracy - current_accuracy,
        'infrastructure_needs': [],
        'technical_improvements': [],
        'evaluation_frameworks': [],
    }
    
    # TODO: Define specific improvements needed for each category
    if current_accuracy < target_accuracy:
        # TODO: Identify technical improvements
        # Examples: better chunking, fine-tuned embeddings, etc.
        pass
    
    # TODO: Define infrastructure requirements
    # Examples: caching, monitoring, load balancing
    
    # TODO: Define evaluation needs
    # Examples: RAGAS framework, human evaluation loops
    
    return production_requirements
```

#### Task 5.1.2: Create Improvement Roadmap
```python
# TODO: Complete the roadmap function
def create_improvement_roadmap(production_requirements):
    """Create prioritized roadmap for production readiness"""
    
    roadmap_phases = {
        'Phase 1 (Immediate)': [],
        'Phase 2 (Short-term)': [],
        'Phase 3 (Long-term)': [],
    }
    
    # TODO: Prioritize improvements by impact and effort
    # TODO: Assign improvements to appropriate phases
    # TODO: Estimate effort and expected impact for each
    
    return roadmap_phases
```

---

## 🔧 Implementation Tips & Code Snippets

### Error Handling Pattern
```python
# TODO: Use this pattern throughout your implementation
try:
    # Your main logic here
    pass
except SpecificException as e:
    # Handle specific errors appropriately
    logger.error(f"Specific error: {e}")
    # Return appropriate fallback
except Exception as e:
    # Handle unexpected errors
    logger.error(f"Unexpected error: {e}")
    # Return safe fallback
```

### Logging Pattern
```python
import logging

# TODO: Add logging to your functions
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def your_function():
    logger.info("Starting function execution")
    try:
        # Your logic
        logger.info("Function completed successfully")
    except Exception as e:
        logger.error(f"Function failed: {e}")
```

### Configuration Management
```python
# TODO: Use environment variables for sensitive data
import os
from dataclasses import dataclass

@dataclass
class Config:
    openai_endpoint: str = os.getenv('OPENAI_ENDPOINT')
    openai_key: str = os.getenv('OPENAI_KEY')
    search_endpoint: str = os.getenv('SEARCH_ENDPOINT')
    search_key: str = os.getenv('SEARCH_KEY')
    
    def validate(self):
        # TODO: Validate all required values are present
        required_fields = ['openai_endpoint', 'openai_key', 'search_endpoint', 'search_key']
        for field in required_fields:
            if not getattr(self, field):
                raise ValueError(f"Missing required configuration: {field}")
```

### Performance Measurement
```python
import time
from contextlib import contextmanager

@contextmanager
def measure_time():
    """TODO: Use this context manager to measure execution time"""
    start_time = time.time()
    try:
        yield
    finally:
        end_time = time.time()
        print(f"Execution time: {end_time - start_time:.2f} seconds")

# Usage:
# with measure_time():
#     result = your_rag_function(query)
```

---

## 🎯 Success Validation

### Quick Check Functions
```python
# TODO: Implement these validation functions

def validate_basic_rag(rag_system):
    """Quick validation that basic RAG is working"""
    test_query = "What is TechCorp's revenue?"
    # TODO: Test and validate response
    pass

def validate_advanced_rag(rag_system):
    """Quick validation that advanced RAG is working"""
    test_queries = [
        "What is TechCorp's revenue?",  # English
        "日本での売上は？",  # Japanese
    ]
    # TODO: Test multilingual capabilities
    pass

def validate_improvements(basic_results, advanced_results):
    """Validate that advanced system shows improvement"""
    # TODO: Compare results and ensure improvement
    pass
```

Remember: These are starting points and snippets. You need to complete the TODO sections with proper implementation logic based on your understanding of RAG systems and the Azure services.