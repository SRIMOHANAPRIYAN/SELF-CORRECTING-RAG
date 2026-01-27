# Autonomous Research Agent

## Hybrid RAG - Self-Correcting, Multi-Source AI Research Assistant

---

## 📖 Project Overview

The Autonomous Research Agent is an advanced AI system designed to overcome the limitations of traditional Retrieval-Augmented Generation (RAG) pipelines. While standard RAG systems often hallucinate or fail when relevant data is missing, this agent employs an intelligent routing mechanism that evaluates its own retrieval quality in real-time.

If the agent detects that internal documents (PDFs) are insufficient to answer a query, it autonomously switches to Web Search (via Tavily API) to fetch up-to-date external information. This **Hybrid Search** approach ensures:

- ✅ High accuracy and relevance
- ✅ Reduced hallucinations
- ✅ Comprehensive answers from multiple sources
- ✅ Intelligent fallback mechanisms
- ✅ Real-time decision making

---

## 🏗️ Technical Architecture

This project moves beyond linear chains (DAGs) and utilizes **LangGraph** to build a cyclic state machine. This allows the agent to "loop," "retry," and "self-correct" based on dynamic decisions.

### High-Level Logic Flow

The agent follows a strict decision-making process:

1. Fetch semantic chunks from the local Vector Database (ChromaDB)
2. A specialized "Grader LLM" evaluates if the chunks are actually relevant to the user's question
3. Proceed to generate an answer using the PDF context
4. Trigger a fallback mechanism to perform a Web Search
5. Synthesize the final answer from the best available source (PDF or Web)


### State Machine Architecture

```
User Query
    ↓
Retrieve from VectorDB (ChromaDB)
    ↓
Grade Documents (Relevance Check)
    ↙            ↘
RELEVANT      IRRELEVANT
    ↓              ↓
Generate      Web Search
(PDF Context) (Tavily API)
    ↘            ↙
    Final Output
```

This cyclic design enables:
- **Self-correction**: The agent re-evaluates at each step
- **Intelligent routing**: Automatically switches between sources
- **Fail-safe mechanisms**: Never dead-ends with "I don't know"
- **Transparent decision-making**: Each step is traceable and auditable

---

## 🔑 Key Features

### 🧠 Hybrid RAG Architecture

Seamlessly blends private knowledge (PDFs) with public internet knowledge:

- **PDF Context**: Fast, secure retrieval from local vector database
- **Web Context**: Real-time, up-to-date information from the internet
- **Intelligent Switching**: Automatically chooses the best source based on document relevance
- **Answer Synthesis**: Combines insights from both sources when needed

### 🛡️ Hallucination Guardrails

Implements an LLM-as-a-Judge step to strictly filter out irrelevant document chunks:

- **Pre-Generation Validation**: Grader LLM evaluates retrieval quality before generation
- **Relevance Scoring**: Each retrieved chunk is scored for semantic alignment
- **Fallback Triggered**: If relevance score is below threshold, web search is activated
- **Quality Assurance**: Prevents LLM from fabricating information without proper context

### 🔄 Self-Correction Loop

Unlike static bots, this agent dynamically decides when to use tools:

- **Continuous Evaluation**: Loops back to grade results and adjust strategy
- **No Dead Ends**: If PDF retrieval fails, seamlessly switches to web search
- **Context-Aware**: Understands when a question requires real-time or external data
- **Adaptive Behavior**: Learns from failure patterns within a session

### ⚡ Optimized Performance

High-speed inference and low-latency retrieval:

- **Google Gemini 1.5 Flash**: Fast, cost-efficient LLM inference
- **ChromaDB**: Embedded vector database for millisecond-level semantic search
- **Tavily API**: AI-optimized web search for relevant external data
- **Lightweight Architecture**: Runs efficiently on standard hardware

### 📊 Transparent UI

Built with Streamlit, featuring real-time state visualization:

- **Real-time Status Updates**: User sees "Grading...", "Searching Web...", "Generating..."
- **Step-by-Step Visualization**: Clear indication of agent's thought process
- **Trust Building**: Transparency creates confidence in AI decisions
- **User Feedback**: Enables users to understand why certain sources were chosen

---

## 🔧 Tech Stack

### Orchestration Layer

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Orchestration** | LangChain & LangGraph | Managing agent state, cyclic workflows, and tool calling |
| **LLM Engine** | Google Gemini 1.5 Flash | Reasoning, grading, and answer generation |
| **Vector Database** | ChromaDB (Local) | Storing and retrieving document embeddings (Vector Search) |
| **Embeddings** | Google GenAI Embeddings | Converting text into high-dimensional vector space (embedding-001) |
| **Web Search Tool** | Tavily API | AI-optimized search engine for fetching real-time external data |
| **Frontend** | Streamlit | Interactive web interface for user interaction and deployment |

### Component Responsibilities

**LangChain & LangGraph**
- State management across agent lifecycle
- Tool orchestration and execution
- Decision logic implementation
- Cyclic workflow coordination

**Google Gemini 1.5 Flash**
- Fast inference for grading and generation
- Cost-effective reasoning at scale
- High-quality answer synthesis

**ChromaDB**
- Persistent embedding storage
- Semantic similarity search
- Sub-100ms retrieval latency

**Google GenAI Embeddings**
- Convert documents to semantic vectors
- Maintain consistency with Gemini
- High-quality semantic understanding

**Tavily API**
- Fetch trending and relevant web content
- Filter and rank results by relevance
- Real-time information retrieval

**Streamlit**
- Deploy agent as interactive web app
- Real-time UI updates during agent execution
- File upload for PDF management
- Session state management

---

## 🎯 Agent Decision Flow

### Step 1: Document Retrieval

```
User Query → ChromaDB Semantic Search → Top-K Relevant Chunks Retrieved
```

- Converts user query to embedding
- Performs cosine similarity search
- Returns top-K most similar document chunks
- Maintains retrieval confidence scores

### Step 2: Relevance Grading

```
Retrieved Chunks → Grader LLM → Relevance Score (Yes/No/Partial)
```

The Grader LLM uses strict evaluation criteria:

- **Semantic Match**: Does chunk address the query topic?
- **Specificity**: Does chunk contain specific information needed?
- **Completeness**: Is information sufficient for answer generation?
- **No Hallucination**: Grader rejects generic or irrelevant content

### Step 3: Intelligent Routing

```
If Relevance ≥ Threshold
    → Proceed to PDF-Based Generation
Else
    → Trigger Web Search via Tavily
```

**Decision Criteria:**
- Relevance score threshold: 0.7+ (tunable)
- Multiple chunks below threshold → Web search triggered
- Partial relevance → Attempt PDF generation first, supplement with web if needed

### Step 4: Answer Generation

**For PDF Context:**
- Direct LLM synthesis from retrieved chunks
- Maintains document citations
- Preserves technical accuracy

**For Web Context:**
- Synthesizes from Tavily search results
- Adds source attribution and URLs
- Ensures currency of information

**For Hybrid Context:**
- Combines insights from both sources
- Prioritizes accuracy and completeness
- Provides dual-source verification

### Step 5: Output & Transparency

- **Final Answer**: Comprehensive response to user query
- **Source Attribution**: Indicates PDF or Web source
- **Confidence Score**: Agent's confidence in answer quality
- **Execution Trace**: Optional step-by-step visibility

---

## 🚀 Workflow Example

### Scenario: Document-Heavy Query

**User Query:** "What are the key findings from the Q4 2025 sales report?"

```
1. RETRIEVE
   └─ Search ChromaDB for "Q4 2025 sales"
   └─ Retrieved: 5 chunks from sales_report.pdf
   
2. GRADE
   └─ Grader evaluates relevance
   └─ All chunks score 0.85+ (Highly Relevant)
   
3. DECIDE
   └─ Decision: Use PDF Context ✓
   
4. GENERATE
   └─ LLM synthesizes answer from PDF chunks
   └─ Cites specific sections and page numbers
   
5. OUTPUT
   └─ "Based on Q4 2025 Sales Report: [Answer]"
   └─ Source: Internal PDF Document
   └─ Confidence: 95%
```

### Scenario: Missing Document Information

**User Query:** "What are the latest developments in AI regulation?"

```
1. RETRIEVE
   └─ Search ChromaDB for "AI regulation"
   └─ Retrieved: 2 chunks from 2024 whitepaper (outdated)
   
2. GRADE
   └─ Grader evaluates relevance
   └─ Chunks score 0.45 (Insufficient for current question)
   
3. DECIDE
   └─ Decision: Trigger Web Search ✗
   
4. WEB SEARCH
   └─ Tavily searches: "AI regulation 2025 2026"
   └─ Returns: 8 recent news articles and policy docs
   
5. GENERATE
   └─ LLM synthesizes from latest web sources
   └─ Incorporates 2025-2026 developments
   
6. OUTPUT
   └─ "Based on recent developments: [Answer]"
   └─ Sources: Latest news and policy documents
   └─ Confidence: 92%
   └─ Note: PDF context insufficient; web search performed
```

---

## 📊 Hallucination Reduction Mechanisms

### Multi-Layer Validation

1. **Retrieval Layer**: ChromaDB ensures semantic relevance before generation
2. **Grading Layer**: LLM-as-Judge validates retrieved context
3. **Generation Layer**: LLM synthesizes only from validated sources
4. **Routing Layer**: Fallback to web search prevents "best guess" scenarios

### Metrics Tracked

- Retrieval Confidence: Semantic similarity scores
- Grading Confidence: Relevance classification certainty
- Source Attribution: Which source provided the answer
- Answer Confidence: Final model's confidence in synthesis

---

## 🔮 Future Improvements

### Multi-Modal Support

**Enhanced Capabilities:**
- Enable the agent to analyze images and charts within PDFs
- OCR support for scanned documents
- Table and diagram interpretation
- Visual question answering over document images

**Implementation Approach:**
- Integrate Gemini's multimodal capabilities
- Extend vector database to support image embeddings
- Create specialized graders for visual content

### Chat Memory & Conversation History

**Current Limitation:**
- Session-based history only
- No persistent multi-turn conversations
- Each query treated independently

**Planned Enhancement:**
- Implement conversational memory using LangGraph's state persistence
- Reference previous exchanges in context
- Build conversation chains for follow-up questions
- Store conversation summaries for long-term context

**Database Strategy:**
- PostgreSQL for persistent conversation storage
- Vector embeddings of conversation history
- Automatic summarization for long conversations

### Source Citations with Precision

**Current Capability:**
- General source attribution (PDF or Web)

**Enhanced Feature:**
- Precise page number references for PDF answers
- Section and chapter identification
- Document metadata (author, date, version)
- URL and publication date for web sources
- Confidence scores per citation

**Implementation:**
- Extend chunk metadata with precise location info
- Implement citation tracking in LLM generation
- Create formatted bibliography section
- Provide source verification links

### Additional Enhancements

**Performance Optimization:**
- Caching for frequently asked questions
- Batch processing for multiple documents
- Parallel retrieval and web search

**Advanced Features:**
- Follow-up question suggestion
- Answer summarization in multiple formats
- Export conversations with citations
- Custom grading criteria per domain

**Monitoring & Analytics:**
- Track question patterns and sources used
- Monitor hallucination rates
- Measure answer accuracy through feedback
- Identify knowledge gaps in document base

---

## 💼 Production Deployment

### Scalability Considerations

**Horizontal Scaling:**
- Deploy multiple agent instances behind load balancer
- Use managed ChromaDB service for vector storage
- Cache frequently used embeddings

**Cost Optimization:**
- Use Gemini 1.5 Flash for cost-efficient inference
- Implement request batching for embeddings
- Optimize Tavily API calls with smart triggering

**Monitoring & Logging:**
- Track agent decisions and source selection
- Monitor latency across components
- Log hallucination incidents for analysis
- Alert on quality degradation

### Security & Privacy

**Data Protection:**
- Encrypt PDFs at rest and in transit
- Implement access controls for document uploads
- Anonymize user queries in logs
- Comply with data retention policies

**API Security:**
- Validate and sanitize user inputs
- Rate limit API calls
- Implement authentication/authorization
- Monitor for adversarial prompts

---

## 📈 Performance Metrics

### Quality Metrics

| Metric | Target | Description |
|--------|--------|-------------|
| **Retrieval Relevance** | 80%+ | Percentage of retrieved chunks relevant to query |
| **Grading Accuracy** | 90%+ | Correctness of relevance judgments |
| **Answer Accuracy** | 85%+ | Factual correctness of generated answers |
| **Hallucination Rate** | <5% | Percentage of responses with unsupported claims |

### Performance Metrics

| Metric | Target | Description |
|--------|--------|-------------|
| **Latency (PDF)** | <2s | Time for PDF-based answer generation |
| **Latency (Web)** | <5s | Time including web search |
| **Throughput** | 100 req/min | Concurrent user capacity |
| **Availability** | 99.5% | System uptime |

---

## 🎓 Key Learnings

### Architecture Insights

- **Hybrid approach outperforms single-source RAG**: Flexibility to choose source prevents dead-ends
- **LLM-as-Judge is essential**: Grading step dramatically reduces hallucinations
- **Cyclic workflows enable intelligence**: Loops allow dynamic decision-making unavailable in linear chains
- **State machines are cleaner than prompt engineering**: LangGraph's structured approach is more maintainable

### Technical Decisions

- **Gemini 1.5 Flash > larger models**: Fast inference matters more than model size for agentic loops
- **ChromaDB for local retrieval**: Embedded solution provides speed and privacy
- **Tavily API for web search**: Purpose-built AI search outperforms generic search engines
- **Streamlit for transparency**: Real-time UI updates build user trust in AI decisions

### Business Value

- **Reduced hallucination = increased trust**: Users rely on answers backed by visible sources
- **Hybrid search = better coverage**: Covers both proprietary and public knowledge
- **Transparent reasoning = explainability**: Users understand why answers came from specific sources
- **Self-correcting loops = fewer dead ends**: Agent always provides useful response or admits limitations

---

## 📌 Conclusion

The Autonomous Research Agent represents a significant advancement in RAG technology. By combining intelligent document grading, strategic fallback mechanisms, and transparent UI design, it overcomes fundamental limitations of traditional RAG systems.

### Key Achievements

- ✅ **Hybrid intelligence**: Seamlessly combines internal and external knowledge sources
- ✅ **Hallucination-aware**: LLM-as-Judge prevents generation from poor context
- ✅ **Self-correcting**: Cyclic workflows enable intelligent decision-making
- ✅ **Transparent**: Real-time UI shows reasoning and source selection
- ✅ **Production-ready**: Scalable, secure, and monitorable architecture

### Vision

Future iterations will expand multimodal support, implement persistent memory, and add precise source citations. The foundation established by this project enables rapid iteration and enhancement based on real-world usage patterns.

This agent demonstrates that advanced AI doesn't require complex prompting—it requires smart architecture, clear decision logic, and transparent execution. The result is a system that users trust because they can see exactly how it arrives at answers.

---

**Project Status:** Production Ready
**Last Updated:** January 2026
**Next Phase:** Multimodal Support & Persistent Memory Implementation
