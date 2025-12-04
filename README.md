# 🎯 Azure RAG Workshop
## Building Production-Ready Retrieval-Augmented Generation Systems

A comprehensive hands-on workshop for building and comparing RAG (Retrieval-Augmented Generation) systems using Azure OpenAI and Azure AI Search, featuring complex multilingual data and enterprise-grade implementations.

## 📋 Workshop Overview

This workshop demonstrates the evolution from basic RAG implementations to advanced, production-ready systems through practical, hands-on exercises. You'll work with real-world complexity including multilingual content, financial tables, and enterprise documentation.

### 🎯 What You'll Learn

- **RAG Fundamentals**: Build basic keyword-based RAG systems
- **Advanced Techniques**: Implement hybrid search with semantic understanding
- **Multilingual Support**: Handle Japanese and English content seamlessly  
- **Enterprise Patterns**: Work with complex financial and structured data
- **Performance Analysis**: Compare systems and understand limitations
- **Production Requirements**: Learn what's needed for 90%+ accuracy

### 📊 Workshop Results

| System | Accuracy | Features | Use Case |
|--------|----------|----------|----------|
| **Basic RAG** | ~65% | Keyword search + OpenAI | Learning/POC |
| **Advanced RAG** | ~78% | Hybrid search + multilingual | Demo/pilot |
| **Production RAG** | 90%+ | Full enterprise features | Production |

## 🛠️ Prerequisites

### Azure Services Required
- **Azure OpenAI Service** with GPT-4o-mini deployment
- **Azure AI Search** service with semantic search enabled
- Active Azure subscription with appropriate permissions

### Development Environment
- **Python 3.8+** installed
- **VS Code** with Jupyter extension (recommended)
- **Git** for repository management

### Technical Knowledge
- Basic Python programming
- Understanding of AI/ML concepts
- Familiarity with Azure services (helpful)

## 🚀 Quick Start

### 1. Configure Azure Services
Create a `.env` file in the root directory:
```env
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-openai-api-key
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini
AZURE_SEARCH_ENDPOINT=https://your-search-service.search.windows.net/
AZURE_SEARCH_API_KEY=your-search-admin-key
AZURE_SEARCH_INDEX_NAME=rag-demo
```

### 2. Start the Workshop
Choose your learning path:

**🎓 Guided Learning (Recommended for beginners)**
1. Open `EXERCISES.md` - High-level guidance and exercises
2. Follow `EXERCISE_GUIDE.md` - Detailed implementation tasks
3. Use `Exercises_solution.ipynb` as reference when needed

**🚀 Direct Implementation (For experienced developers)**
1. Open `RAG_Workshop_Notebook.ipynb` - Complete implementation
2. Run cells to see working examples
3. Modify and experiment with the code

## 📁 Repository Structure

```
aitraining-rag/
├── 📓 Exercises_solution.ipynb         # Solutions with explanations
├── 📋 EXERCISES.md                     # High-level workshop guide
├── 📋 EXERCISE_GUIDE.md               # Detailed coding exercises
├── 📋 README.md                       # This file
├── 📁 data/                          # External data files
│   ├── 📄 complex_documents.json     # Enterprise sample dataset
│   └── 🐍 data_loader.py            # Data loading utilities
```

## 📚 Learning Paths

### 🎓 Path 1: Structured Learning (2-3 hours)
**Best for:** First-time learners, teams, workshops

1. **Read** `EXERCISES.md` for overview and objectives
2. **Follow** `EXERCISE_GUIDE.md` with step-by-step coding tasks
3. **Reference** `Exercises_solution.ipynb` when stuck

### 🚀 Path 2: Direct Implementation (1-2 hours)  
**Best for:** Experienced developers, quick implementation

1. **Open** `Exercises_solution.ipynb` in VS Code
2. **Run** all cells to see complete working system
3. **Experiment** with modifications and improvements
4. **Study** the comparison between basic and advanced RAG

### 🔬 Path 3: Research & Development (3+ hours)
**Best for:** Production implementation, advanced customization

1. **Start** with Path 1 or 2 to understand basics
2. **Analyze** the production requirements section
3. **Implement** additional improvements beyond the workshop
4. **Measure** performance with your own datasets


## 🎯 Workshop Exercises

### Phase 1: Environment Setup (20 min)
- Configure Azure services and credentials
- Load and analyze complex multilingual dataset
- Validate document structure and statistics

### Phase 2: Basic RAG (30 min)
- Implement keyword-based document search
- Build simple text generation pipeline
- Test with complex questions and measure performance

### Phase 3: Advanced RAG (30 min)
- Create hybrid search with multiple strategies
- Add multilingual support and query expansion
- Implement document reranking and context organization

### Phase 4: Evaluation (20 min)
- Compare basic vs advanced systems side-by-side
- Analyze improvement metrics and failure patterns
- Understand why 78% accuracy isn't production-ready

### Phase 5: Production Planning (15 min)
- Identify requirements for 90%+ accuracy
- Create roadmap for enterprise deployment
- Plan infrastructure and evaluation frameworks

## 📊 Expected Results

### System Performance Comparison

| Metric | Basic RAG | Advanced RAG | Improvement |
|--------|-----------|--------------|-------------|
| **Search Recall** | 65% | 87% | +34% |
| **Answer Completeness** | 70% | 92% | +31% |
| **Multilingual Accuracy** | 45% | 85% | +89% |
| **Table Data Extraction** | 50% | 88% | +76% |
| **Response Relevance** | 75% | 91% | +21% |

### Success Criteria

✅ **Minimum**: Build both systems, demonstrate improvement, understand limitations  
✅ **Advanced**: Achieve 75-78% accuracy, handle multilingual queries, process tables  
✅ **Expert**: Approach 80% accuracy, design production roadmap, implement custom metrics  


## 📖 Additional Resources

### Azure Documentation
- [Azure OpenAI Service](https://docs.microsoft.com/azure/cognitive-services/openai/)
- [Azure AI Search](https://docs.microsoft.com/azure/search/)
- [RAG Architecture Guide](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)

### Advanced Topics
- [Semantic Chunking Strategies](https://learn.microsoft.com/azure/search/semantic-search-overview)
- [Multi-vector Embeddings](https://learn.microsoft.com/azure/search/vector-search-overview)
- [RAGAS Evaluation Framework](https://docs.ragas.io/)
- [Production RAG Patterns](https://learn.microsoft.com/azure/architecture/ai-ml/architecture/rag-pattern)

### Tools & Libraries
- `azure-search-documents`: Python SDK for Azure AI Search
- `openai`: Python SDK for Azure OpenAI  
- `langchain`: Framework for LLM applications
- `ragas`: RAG system evaluation framework


**Ready to build enterprise-grade RAG systems with Azure AI!** 🚀

---

*Last updated: December 2025 | Workshop Duration: 2-3 hours | Difficulty: Intermediate-Advanced*