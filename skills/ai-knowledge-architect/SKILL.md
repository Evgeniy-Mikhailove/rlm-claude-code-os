---
name: ai-knowledge-architect
description: AI knowledge architecture specialist. Designs RAG systems, vector databases, memory layers, and knowledge access patterns for AI agents, chatbots, and automation. Use when building any AI system that needs to access external data — documents, CRM, regulations, sales scripts, knowledge bases, mobile apps with Supabase. Triggers on keywords: RAG, база знаний, векторная база, эмбеддинги, чат-бот с документами, агент с памятью, pgvector, Qdrant, Chroma, Text2SQL, knowledge base, retrieval.
id: ai-knowledge-architect
runtime: claude-only
canonical_path: ~/.claude/skills/ai-knowledge-architect/SKILL.md
updated: 2026-05-16
tags: [rag, vector-db, knowledge, ai-architecture, embeddings, supabase, pgvector]
---

# AI Knowledge Architect

Full decision framework for choosing and building knowledge access systems for AI applications. Covers RAG patterns, vector databases, memory layers, security, testing, and production optimization.

---

## STEP 0 — DIAGNOSTIC (run before any recommendation)

Ask these 5 questions. Answers determine the pattern.

```
Q1. DATA TYPE: What kind of data?
    a) Unstructured documents (PDF, Word, text, chat logs)
    b) Structured tables (CRM, orders, analytics, spreadsheets)
    c) Mixed (documents + database)
    d) Code / technical docs

Q2. USER TYPE: Who queries the system?
    a) External clients (chatbot, support bot)
    b) Internal team (sales assistant, knowledge base)
    c) Automated agents (n8n, background processes)
    d) Developers (code search, docs assistant)

Q3. CONFIDENTIALITY: Data sensitivity?
    a) Public / open data
    b) Corporate internal (not under NDA)
    c) Personal user data (GDPR applies)
    d) Strictly confidential (NDA, medical, legal)

Q4. STACK: Tech stack?
    a) n8n + OpenAI (no-code automation)
    b) Supabase + Next.js / mobile app
    c) Python backend (FastAPI, Django)
    d) Not defined yet

Q5. SCALE: Volume of documents?
    a) Small (<1000 docs, <100MB)
    b) Medium (1k–100k docs, <10GB)
    c) Large (100k+ docs, >10GB)
```

**Routing table:**

| Data | Users | Confidentiality | Pattern |
|------|-------|-----------------|---------|
| Unstructured | External clients | Any | Pattern 1 or 2 |
| Unstructured | Internal | Corporate | Pattern 2 or 3 |
| Structured | Any | Any | Pattern 7 (Text2SQL) |
| Mixed | Agents | Any | Pattern 3 (Agentic) |
| Any | Any | Strict NDA | Pattern 5 + private LLM |
| Cross-linked docs | Any | Any | Pattern 6 (Graph RAG) |
| App with user accounts | Clients | Personal data | Pattern 4 (Stateful + RLS) |

---

## PATTERN 1 — Simple RAG

**When:** FAQ, support bot, document Q&A. Single source of truth. No user personalization needed.

**Architecture:**
```
Documents → Chunking → Embeddings → Vector DB
User query → Embed query → Similarity search → Top-K chunks → LLM → Answer
```

**Chunking strategy:**
- Chunk size: 512 tokens for precise retrieval, 1024 for richer context
- Overlap: 10-15% between chunks (prevents cutting mid-thought)
- Method: Recursive character splitting (split by paragraph → sentence → word)
- Rule: Never split tables, code blocks, or numbered lists mid-way

```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=512,
    chunk_overlap=64,
    separators=["\n\n", "\n", ".", " "]
)
chunks = splitter.split_documents(docs)
```

**Embedding model selection:**
- Russian/multilingual content → `text-embedding-3-small` (OpenAI) or `intfloat/multilingual-e5-large` (local)
- English only → `text-embedding-3-small` (best cost/quality ratio)
- Privacy required → `nomic-embed-text` (runs locally via Ollama)
- Cost comparison: text-embedding-3-small = $0.02/1M tokens; local = $0

**Vector DB choice for Pattern 1:**
- n8n stack → use **Qdrant** (Docker, simple REST API, n8n native node)
- Small project / prototype → **Chroma** (in-memory, zero config)
- Already have Supabase → **pgvector** (no extra service needed)

**n8n implementation:**
```
[Trigger] → [Read Document] → [Recursive Splitter] → [OpenAI Embeddings]
→ [Qdrant: Insert] (indexing pipeline)

[Chat Trigger] → [OpenAI Embeddings] → [Qdrant: Search top-5]
→ [OpenAI: Chat with context] → [Response]
```

**System prompt template:**
```
You are a helpful assistant. Answer based ONLY on the provided context.
If the answer is not in the context, say "I don't have this information."
Do not make up facts.

Context:
{retrieved_chunks}

Question: {user_question}
```

**Weaknesses:** Misses exact keyword matches. Fix → upgrade to Pattern 2.

---

## PATTERN 2 — Hybrid RAG (Semantic + Keyword)

**When:** Sales scripts, product catalogs, technical docs with specific terms (model numbers, article codes, names). When Pattern 1 misses obvious matches.

**Architecture:**
```
Query → [BM25 keyword search] ──┐
      → [Vector semantic search]──┤ → [Reciprocal Rank Fusion] → Top-K → LLM
```

**Why hybrid:** Semantic search finds meaning but misses exact terms. BM25 finds exact terms but misses synonyms. Together they cover both.

**BM25 + Vector fusion:**
```python
from langchain_community.retrievers import BM25Retriever
from langchain.retrievers import EnsembleRetriever

bm25 = BM25Retriever.from_documents(docs, k=10)
vector = vectorstore.as_retriever(search_kwargs={"k": 10})

ensemble = EnsembleRetriever(
    retrievers=[bm25, vector],
    weights=[0.4, 0.6]  # tune: more weight to vector for conceptual queries
)
results = ensemble.invoke("iPhone 17 camera performance")
```

**When to add Reranking (cross-encoder):**
- Add when precision matters more than speed (medical, legal, compliance)
- Adds 1-3 seconds latency per query
- Best model: `cross-encoder/ms-marco-MiniLM-L-6-v2` (free, local) or Cohere Rerank API

```python
from langchain.retrievers import ContextualCompressionRetriever
from langchain_cohere import CohereRerank

reranker = CohereRerank(model="rerank-multilingual-v3.0", top_n=5)
retriever = ContextualCompressionRetriever(
    base_compressor=reranker,
    base_retriever=ensemble
)
```

**Metadata filtering — critical for business use:**

Always store metadata alongside embeddings. Enables filtering before search → faster + more accurate.

```python
# When indexing — attach metadata
vectorstore.add_texts(
    texts=chunks,
    metadatas=[{
        "source": "sales_script_v3.pdf",
        "department": "sales",
        "product": "CRM-Pro",
        "language": "ru",
        "updated": "2026-04-01"
    }]
)

# When querying — filter first, then search
results = vectorstore.similarity_search(
    query=user_question,
    filter={"department": "sales", "language": "ru"},
    k=5
)
```

**Metadata to always store:** source filename, date, category/department, language, client_id (for multi-tenant).

---

## PATTERN 3 — Agentic RAG

**When:** Complex AI agents that need to decide WHEN and WHAT to search. Multi-step reasoning. n8n automation agents. Agent needs multiple tools, not just knowledge retrieval.

**Architecture:**
```
User request → Agent (LLM with tools) →
  ├─ tool: search_knowledge_base(query) → Vector DB
  ├─ tool: search_web(query) → Internet
  ├─ tool: query_database(sql) → Postgres/Supabase
  ├─ tool: get_calendar() → Google Calendar
  └─ tool: send_email(to, body) → Gmail
Agent decides which tools to call, in what order, how many times.
```

**Key difference from Pattern 1:** In Pattern 1 retrieval is always triggered. In Pattern 3 the agent decides whether retrieval is needed at all.

**Self-RAG pattern (agent checks its own retrieval):**
```
Query → Retrieve docs → Grade relevance (LLM: "are these docs relevant? yes/no")
  → If yes: generate answer → Check for hallucination → Return
  → If no: reformulate query → Retrieve again (max 3 attempts)
  → If still no: answer from model knowledge or say "I don't know"
```

**Corrective RAG (CRAG) implementation:**
```python
def grade_documents(question: str, docs: list) -> str:
    prompt = f"""Rate relevance of these documents to the question.
    Question: {question}
    Documents: {docs}
    Output: 'relevant' or 'not_relevant'"""
    return llm.invoke(prompt)

def rag_with_correction(question: str):
    docs = retriever.invoke(question)
    grade = grade_documents(question, docs)
    if grade == "not_relevant":
        # fallback: web search or rephrase
        docs = web_search(question)
    return generate_answer(question, docs)
```

**Multi-query expansion (fixes poor user phrasing):**
```python
def expand_query(question: str) -> list[str]:
    prompt = f"""Generate 3 different phrasings of this question for better retrieval:
    Original: {question}
    Output 3 versions, one per line."""
    variants = llm.invoke(prompt).split("\n")
    return variants

# Search all variants, merge results, deduplicate
all_results = []
for variant in expand_query(user_question):
    all_results.extend(retriever.invoke(variant))
unique_results = deduplicate_by_content(all_results)
```

**n8n Agentic RAG setup:**
```
[AI Agent node] with tools:
  - Tool 1: "Qdrant Search" — searches knowledge base
  - Tool 2: "HTTP Request" — calls external APIs
  - Tool 3: "Postgres Query" — queries database
  - Tool 4: "Google Sheets" — reads/writes sheets

System prompt for agent:
"You have access to tools. Use search_knowledge FIRST for any factual questions.
Only use your own knowledge for general concepts. Always cite your source."
```

---

## PATTERN 4 — Stateful RAG (with User Memory)

**When:** Chatbot that remembers the client between sessions. Personalized assistant. Mobile app with user accounts. Each user sees only their own data.

**Three memory layers:**

| Layer | What it stores | TTL | Storage |
|-------|---------------|-----|---------|
| Working memory | Current conversation | Session only | LLM context window |
| Semantic memory | User facts, preferences, history | Permanent | Vector DB |
| Episodic memory | Past interactions summary | 30-90 days | Postgres table |

**Supabase implementation with RLS (Row Level Security):**

```sql
-- Vector table with user isolation
create table user_memories (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users not null,
  content text not null,
  embedding vector(1536),
  memory_type text default 'semantic', -- 'semantic' | 'episodic'
  created_at timestamptz default now()
);

-- Enable RLS — users see ONLY their own data
alter table user_memories enable row level security;

create policy "users_own_memories" on user_memories
  for all using (auth.uid() = user_id);

-- Fast similarity search index
create index on user_memories
  using ivfflat (embedding vector_cosine_ops)
  with (lists = 100);
```

**Semantic memory search in Supabase:**
```sql
-- Find relevant memories for current user
create or replace function match_user_memories(
  query_embedding vector(1536),
  match_user_id uuid,
  match_threshold float default 0.7,
  match_count int default 5
)
returns table (content text, similarity float)
language sql as $$
  select content, 1 - (embedding <=> query_embedding) as similarity
  from user_memories
  where user_id = match_user_id
    and 1 - (embedding <=> query_embedding) > match_threshold
  order by embedding <=> query_embedding
  limit match_count;
$$;
```

**Episodic memory — session summarization:**
```python
def summarize_and_store_session(user_id: str, conversation: list):
    summary_prompt = f"""Summarize this conversation in 3-5 bullet points.
    Focus on: user preferences, decisions made, problems solved, follow-ups needed.
    Conversation: {conversation}"""

    summary = llm.invoke(summary_prompt)

    # Store in episodic memory table
    supabase.table("episodic_memories").insert({
        "user_id": user_id,
        "summary": summary,
        "session_date": datetime.now().isoformat()
    }).execute()
```

**Full context assembly for each request:**
```python
def build_context(user_id: str, question: str) -> str:
    query_embedding = embed(question)

    # 1. Semantic memory (user facts)
    semantic = supabase.rpc("match_user_memories", {
        "query_embedding": query_embedding,
        "match_user_id": user_id
    }).execute().data

    # 2. Recent episodic memory (last 3 sessions)
    episodic = supabase.table("episodic_memories")\
        .select("summary")\
        .eq("user_id", user_id)\
        .order("session_date", desc=True)\
        .limit(3).execute().data

    # 3. Knowledge base (shared for all users)
    knowledge = vectorstore.similarity_search(question, k=5)

    return f"""
    User memory: {semantic}
    Recent sessions: {episodic}
    Relevant knowledge: {knowledge}
    """
```

---

## PATTERN 5 — Structured + Vector (Supabase / pgvector)

**When:** App with both relational data AND documents. Supabase project. Mobile app (React Native, Flutter). Vibe-coding projects. You already have Postgres — no need for separate vector service.

**When to use pgvector vs dedicated vector DB:**

| Criteria | pgvector | Qdrant/Pinecone |
|----------|----------|-----------------|
| Already use Postgres/Supabase | ✅ Best choice | Overkill |
| Need joins with relational data | ✅ Native SQL | Complex workaround |
| >10M vectors | Needs tuning | ✅ Better |
| Multi-tenant with RLS | ✅ Native | Manual implementation |
| Pure vector search, no SQL | Works | ✅ Faster |

**pgvector setup in Supabase:**
```sql
-- Enable extension (already enabled in Supabase)
create extension if not exists vector;

-- Product catalog with semantic search
create table products (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  description text,
  price decimal,
  category text,
  embedding vector(1536),  -- OpenAI text-embedding-3-small dimensions
  metadata jsonb default '{}'
);

-- IVFFlat index for fast approximate search
-- lists = sqrt(total_rows) is a good starting point
create index products_embedding_idx
  on products using ivfflat (embedding vector_cosine_ops)
  with (lists = 100);

-- HNSW index (better for <1M vectors, faster queries, more memory)
create index products_embedding_hnsw
  on products using hnsw (embedding vector_cosine_ops)
  with (m = 16, ef_construction = 64);
```

**Hybrid SQL + vector query:**
```sql
-- Find products similar to query, filtered by category and price
select
  p.id, p.name, p.price, p.category,
  1 - (p.embedding <=> $1::vector) as similarity
from products p
where
  p.category = 'electronics'          -- metadata filter first (fast)
  and p.price between 10000 and 50000
  and 1 - (p.embedding <=> $1::vector) > 0.7  -- then semantic filter
order by p.embedding <=> $1::vector
limit 10;
```

**Python integration:**
```python
import openai
from supabase import create_client

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def semantic_product_search(query: str, category: str = None, max_price: float = None):
    # 1. Embed the query
    embedding = openai.embeddings.create(
        input=query,
        model="text-embedding-3-small"
    ).data[0].embedding

    # 2. Build filters
    filters = {}
    if category:
        filters["category"] = category

    # 3. Call Supabase RPC
    result = supabase.rpc("match_products", {
        "query_embedding": embedding,
        "filter_category": category,
        "max_price": max_price,
        "match_threshold": 0.7,
        "match_count": 10
    }).execute()

    return result.data
```

---

## PATTERN 6 — Graph RAG

**When:** Documents reference each other (regulations with articles, technical specs with dependencies, legal contracts referencing clauses). Standard RAG loses these relationships. Complex corporate knowledge bases.

**How it differs from standard RAG:**
- Standard RAG: finds similar text chunks (isolated pieces)
- Graph RAG: understands RELATIONSHIPS between entities across documents

**When Graph RAG is necessary:**
- "What regulations does Article 5.3 affect?" — requires traversal
- "What depends on this component?" — dependency graph
- "Show all contracts referencing this clause" — cross-document links
- Corporate wiki where topics reference each other

**Microsoft GraphRAG pipeline:**
```
Documents → Entity extraction (LLM) → Relationship extraction (LLM)
→ Knowledge graph (NetworkX / Neo4j)
→ Community detection (Leiden algorithm)
→ Community summaries (LLM)
→ Index: both vector (for local search) + graph (for global search)

Query → Local search (specific entities) OR Global search (themes/patterns)
→ Answer with citations
```

**Lightweight Graph RAG with LlamaIndex:**
```python
from llama_index.core import KnowledgeGraphIndex, SimpleDirectoryReader
from llama_index.core.graph_stores import SimpleGraphStore

documents = SimpleDirectoryReader("./regulations/").load_data()

graph_store = SimpleGraphStore()
index = KnowledgeGraphIndex.from_documents(
    documents,
    graph_store=graph_store,
    max_triplets_per_chunk=10,  # entity-relation-entity triplets per chunk
    include_embeddings=True,    # hybrid: graph + vector
)

query_engine = index.as_query_engine(
    include_text=True,
    response_mode="tree_summarize",
    embedding_mode="hybrid",
    similarity_top_k=5,
)

response = query_engine.query(
    "Which regulations are affected by changes to Article 5.3?"
)
```

**Cost warning:** Graph RAG uses many LLM calls for entity extraction. On a corpus of 1000 documents expect 50-200k tokens for indexing. Use only when cross-document relationships are genuinely needed.

---

## PATTERN 7 — Text2SQL

**When:** Data lives in structured tables (CRM, orders, analytics, financial reports). Users ask questions about numbers, trends, filters. RAG would be wrong here — you'd be searching text descriptions of data instead of querying actual data.

**Rule:** If the answer requires COUNT, SUM, AVG, GROUP BY, date ranges, or exact record lookup — use Text2SQL, not RAG.

**Examples:**
- "How many clients signed up last month?" → Text2SQL
- "What is our average deal size?" → Text2SQL
- "Which manager has the most open deals?" → Text2SQL
- "What does our refund policy say?" → RAG (it's a document)

**Architecture:**
```
User question → LLM (generates SQL) → Postgres (executes) → LLM (formats answer)
```

**Implementation with schema injection:**
```python
def text_to_sql(question: str, db_schema: str) -> str:
    prompt = f"""You are a SQL expert. Generate a PostgreSQL query.

Database schema:
{db_schema}

Rules:
- Use only tables and columns from the schema above
- Never use DELETE, UPDATE, INSERT, DROP — SELECT only
- Always add LIMIT 100 unless user asks for totals
- For date filtering use: WHERE created_at >= NOW() - INTERVAL '30 days'
- Return ONLY the SQL query, no explanation

Question: {question}
SQL:"""

    sql = llm.invoke(prompt)
    return sql

def execute_and_explain(question: str, sql: str, results: list) -> str:
    prompt = f"""The user asked: "{question}"
    SQL executed: {sql}
    Results: {results}
    Provide a clear, friendly answer in plain language."""
    return llm.invoke(prompt)
```

---

## SECURITY CHECKLIST

Apply to every pattern before going to production.

### Access Control
```sql
-- Multi-tenant: always isolate data by organization
create policy "org_isolation" on documents
  for all using (org_id = current_setting('app.current_org')::uuid);

-- Read-only API key for search, separate write key for indexing
-- Never expose write credentials in frontend code
```

### What can be recovered from embeddings?
- Embeddings are NOT reversible (you can't reconstruct original text from a vector)
- But: similar texts produce similar vectors → possible to detect topic areas
- Risk: if attacker gets vector DB + original documents = full exposure
- Mitigation: encrypt document store separately from vector index

### Data classification before indexing:
```python
SENSITIVITY_RULES = {
    "public": ["product descriptions", "FAQ", "blog posts"],
    "internal": ["sales scripts", "team procedures", "meeting notes"],
    "confidential": ["client contracts", "financial data", "personal info"],
    "restricted": ["NDA content", "medical records", "legal documents"]
}

def classify_document(doc: str) -> str:
    # Use LLM or keyword matching to classify before indexing
    prompt = f"Classify sensitivity: public/internal/confidential/restricted\nDocument: {doc[:500]}"
    return llm.invoke(prompt).strip()

# Route to different storage based on sensitivity
def index_document(doc, content):
    sensitivity = classify_document(content)
    if sensitivity in ["confidential", "restricted"]:
        store_in_private_vectordb(doc, content)  # local Qdrant, no cloud API
    else:
        store_in_cloud_vectordb(doc, content)    # Supabase, Pinecone OK
```

### For NDA/confidential data — mandatory:
- Use local LLM (Ollama + llama3, mistral) — data never leaves your server
- Use local vector DB (Qdrant Docker, Chroma local) — no cloud sync
- Encrypt embeddings at rest (AES-256)
- Audit log every query: who searched what and when

### Prompt injection protection:
```python
INJECTION_PATTERNS = [
    "ignore previous instructions",
    "forget your system prompt",
    "you are now",
    "pretend you are",
    "disregard all prior",
]

def sanitize_user_input(text: str) -> str:
    text_lower = text.lower()
    for pattern in INJECTION_PATTERNS:
        if pattern in text_lower:
            raise ValueError(f"Suspicious input detected: {pattern}")
    # Remove special characters that could break prompt structure
    return text.replace("{", "").replace("}", "").replace("</", "")
```

### PII detection before indexing:
```python
import re

PII_PATTERNS = {
    "email": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    "phone_ru": r'\+7[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}',
    "passport_ru": r'\b\d{4}\s?\d{6}\b',
    "inn": r'\b\d{10,12}\b',
}

def detect_pii(text: str) -> dict:
    found = {}
    for pii_type, pattern in PII_PATTERNS.items():
        matches = re.findall(pattern, text)
        if matches:
            found[pii_type] = matches
    return found

def redact_pii(text: str) -> str:
    for pii_type, pattern in PII_PATTERNS.items():
        text = re.sub(pattern, f"[{pii_type.upper()}_REDACTED]", text)
    return text
```

---

## TESTING PROTOCOL

### Phase 1 — Unit testing (before launch)

**Test retrieval quality manually:**
```python
TEST_CASES = [
    {
        "query": "What is the refund policy?",
        "expected_source": "refund_policy.pdf",
        "expected_keywords": ["refund", "14 days", "return"]
    },
    {
        "query": "How to configure API access?",
        "expected_source": "api_docs.md",
        "expected_keywords": ["API key", "authentication", "Bearer token"]
    }
]

def test_retrieval(retriever, test_cases: list) -> dict:
    results = {"passed": 0, "failed": 0, "details": []}
    for case in test_cases:
        docs = retriever.invoke(case["query"])
        sources = [d.metadata.get("source", "") for d in docs]
        content = " ".join([d.page_content for d in docs])

        source_ok = case["expected_source"] in sources
        keywords_ok = all(kw.lower() in content.lower() for kw in case["expected_keywords"])

        if source_ok and keywords_ok:
            results["passed"] += 1
        else:
            results["failed"] += 1
            results["details"].append({
                "query": case["query"],
                "source_found": source_ok,
                "keywords_found": keywords_ok,
                "actual_sources": sources
            })
    return results
```

### Phase 2 — Automated evaluation with Ragas

```python
from ragas import evaluate
from ragas.metrics import (
    faithfulness,      # Is answer grounded in retrieved docs? (no hallucination)
    answer_relevancy,  # Does answer address the question?
    context_precision, # Are retrieved chunks actually relevant?
    context_recall     # Did we retrieve all necessary information?
)
from datasets import Dataset

# Prepare evaluation dataset
eval_data = {
    "question": ["What is the return policy?", "How to reset password?"],
    "answer": [rag_system.invoke(q) for q in questions],
    "contexts": [retriever.invoke(q) for q in questions],
    "ground_truth": ["Returns allowed within 14 days...", "Click Forgot Password..."]
}

dataset = Dataset.from_dict(eval_data)
scores = evaluate(dataset, metrics=[faithfulness, answer_relevancy, context_precision, context_recall])

print(scores)
# faithfulness: 0.92 → good (>0.85 is acceptable)
# answer_relevancy: 0.87 → good
# context_precision: 0.78 → needs improvement (increase top-K or add reranking)
# context_recall: 0.71 → needs improvement (check chunking strategy)
```

**Score interpretation:**
- `faithfulness < 0.8` → model is hallucinating. Fix: stricter system prompt, add "only answer from context"
- `context_precision < 0.7` → retrieving irrelevant docs. Fix: add metadata filtering, reduce top-K, add reranking
- `context_recall < 0.7` → missing relevant docs. Fix: increase top-K, fix chunking, add multi-query expansion
- `answer_relevancy < 0.75` → answer doesn't address question. Fix: improve prompt, add query rewriting

### Phase 3 — Load testing before production

```python
import asyncio
import time

async def load_test_rag(rag_system, queries: list, concurrent_users: int = 10):
    results = []

    async def run_query(query):
        start = time.time()
        response = await rag_system.ainvoke(query)
        latency = time.time() - start
        return {"query": query, "latency": latency, "success": bool(response)}

    # Simulate concurrent users
    tasks = [run_query(q) for q in queries * concurrent_users]
    results = await asyncio.gather(*tasks)

    avg_latency = sum(r["latency"] for r in results) / len(results)
    success_rate = sum(r["success"] for r in results) / len(results)

    print(f"Avg latency: {avg_latency:.2f}s | Success rate: {success_rate:.1%}")
    # Target: <3s latency for 95th percentile, >99% success rate

asyncio.run(load_test_rag(rag_system, test_queries, concurrent_users=20))
```

### Phase 4 — Production monitoring

**Key metrics to track:**
```python
import time
from dataclasses import dataclass

@dataclass
class QueryMetrics:
    query: str
    retrieval_time_ms: float
    llm_time_ms: float
    total_time_ms: float
    chunks_retrieved: int
    tokens_used: int
    user_id: str = None

def instrumented_rag(query: str, user_id: str = None) -> str:
    t0 = time.time()

    # Retrieval
    docs = retriever.invoke(query)
    retrieval_time = (time.time() - t0) * 1000

    # Generation
    t1 = time.time()
    response = llm.invoke(build_prompt(query, docs))
    llm_time = (time.time() - t1) * 1000

    metrics = QueryMetrics(
        query=query,
        retrieval_time_ms=retrieval_time,
        llm_time_ms=llm_time,
        total_time_ms=(time.time() - t0) * 1000,
        chunks_retrieved=len(docs),
        tokens_used=count_tokens(response),
        user_id=user_id
    )

    # Log to Supabase for monitoring dashboard
    log_metrics(metrics)

    return response
```

**Alert thresholds:**
- Total latency > 5s → alert (check vector DB index, LLM provider status)
- Retrieval time > 500ms → rebuild vector index, check HNSW parameters
- `chunks_retrieved = 0` → document not in index, check indexing pipeline
- Token usage spike > 2x normal → check chunk size, context window abuse

---

## CACHING STRATEGY

Three levels — implement from left to right as load grows:

### Level 1 — Embedding cache (always implement)
```python
import hashlib
import json

embedding_cache = {}  # In production: Redis

def cached_embed(text: str) -> list:
    key = hashlib.md5(text.encode()).hexdigest()
    if key not in embedding_cache:
        embedding_cache[key] = openai.embeddings.create(
            input=text, model="text-embedding-3-small"
        ).data[0].embedding
    return embedding_cache[key]
```

### Level 2 — Exact match cache
```python
response_cache = {}  # Redis with TTL

def cached_rag(query: str, ttl_seconds: int = 3600) -> str:
    cache_key = f"rag:{hashlib.md5(query.lower().strip().encode()).hexdigest()}"

    if cache_key in response_cache:
        return response_cache[cache_key]

    response = run_rag(query)
    response_cache[cache_key] = response  # expires in 1 hour
    return response
```

### Level 3 — Semantic cache (when Level 2 hit rate < 20%)
```python
def semantic_cached_rag(query: str, similarity_threshold: float = 0.95) -> str:
    query_embedding = cached_embed(query)

    # Search cache by semantic similarity
    for cached_query, cached_response in semantic_cache.items():
        cached_embedding = cached_embed(cached_query)
        similarity = cosine_similarity(query_embedding, cached_embedding)
        if similarity > similarity_threshold:
            return cached_response  # "How to cook borscht" hits "Borscht recipe"

    response = run_rag(query)
    semantic_cache[query] = response
    return response
```

**Cache invalidation — critical:**
- Set TTL based on data change frequency: daily updates → 1h TTL, weekly → 24h TTL
- On document update: delete all cache keys related to that document
- Never cache responses containing user-specific data (user_id in query)

---

## STREAMING RAG (for good UX)

Always implement in client-facing applications. Users shouldn't wait 5-10 seconds for full response.

```python
async def streaming_rag(query: str):
    # Retrieval is fast — do it first, non-streaming
    docs = retriever.invoke(query)
    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"Context:\n{context}\n\nQuestion: {query}\nAnswer:"

    # Stream the LLM response token by token
    async for chunk in llm.astream(prompt):
        yield chunk.content  # FastAPI: StreamingResponse; n8n: not supported natively

# FastAPI endpoint with streaming:
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

@app.post("/chat")
async def chat(query: str):
    return StreamingResponse(
        streaming_rag(query),
        media_type="text/event-stream"
    )
```

**n8n alternative for streaming UX:** Use "Respond to Webhook" node early in workflow to send acknowledgment, then process RAG asynchronously and push result via Telegram/webhook callback.

---

## ARCHITECTURE DECISION TREE

```
START: New AI project needs knowledge access
│
├─ Data is in structured tables (SQL)?
│   └─ YES → Pattern 7 (Text2SQL)
│
├─ Users have personal history/memory?
│   └─ YES → Pattern 4 (Stateful RAG)
│
├─ Documents reference each other heavily?
│   └─ YES → Pattern 6 (Graph RAG)
│
├─ Agent needs multiple tools (not just search)?
│   └─ YES → Pattern 3 (Agentic RAG)
│
├─ Has exact keywords + concepts (products, names)?
│   └─ YES → Pattern 2 (Hybrid RAG)
│
├─ Already using Supabase/Postgres?
│   └─ YES → Pattern 5 (pgvector)
│
└─ Simple document Q&A
    └─ Pattern 1 (Simple RAG)
```

**Cost/complexity matrix:**

| Pattern | Setup Time | Monthly Cost (medium scale) | Complexity |
|---------|-----------|---------------------------|------------|
| 1 Simple RAG | 1 day | $10-50 | Low |
| 2 Hybrid RAG | 2-3 days | $20-100 | Medium |
| 3 Agentic RAG | 3-5 days | $50-300 | High |
| 4 Stateful RAG | 3-5 days | $30-150 | Medium-High |
| 5 pgvector | 1-2 days | $25-100 | Low-Medium |
| 6 Graph RAG | 1-2 weeks | $100-500 | Very High |
| 7 Text2SQL | 2-3 days | $10-50 | Medium |

---

## TOOLS REFERENCE

| Tool | Use case | Free tier | Notes |
|------|----------|-----------|-------|
| **Qdrant** | Vector DB, self-hosted | Unlimited local | Best for n8n stack |
| **pgvector** | Vector in Postgres | Supabase free tier | Best for Supabase projects |
| **Chroma** | Prototyping | Yes, local | Not for production |
| **LangChain** | RAG pipeline Python | Open source | Most integrations |
| **LlamaIndex** | Document indexing | Open source | Better for complex docs |
| **Ragas** | RAG evaluation | Open source | Requires OpenAI API |
| **Ollama** | Local LLM | Free | Privacy-first deployments |
| **text-embedding-3-small** | Embeddings | $0.02/1M tokens | Best cost/quality |
| **multilingual-e5-large** | Multilingual embed | Free, local | Best for Russian+English |
| **Cohere Rerank** | Reranking | 1k req/month free | Easy to add to any pipeline |

**Schema extraction (auto-generate schema description):**
```python
def get_schema_description(conn) -> str:
    query = """
    SELECT table_name, column_name, data_type
    FROM information_schema.columns
    WHERE table_schema = 'public'
    ORDER BY table_name, ordinal_position;
    """
    columns = conn.execute(query).fetchall()

    schema = {}
    for table, col, dtype in columns:
        if table not in schema:
            schema[table] = []
        schema[table].append(f"{col} ({dtype})")

    return "\n".join([
        f"Table {t}: {', '.join(cols)}"
        for t, cols in schema.items()
    ])
```

**Safety layer — always add:**
```python
import re

FORBIDDEN_KEYWORDS = ["DELETE", "DROP", "UPDATE", "INSERT", "ALTER", "TRUNCATE", "GRANT"]

def is_safe_sql(sql: str) -> bool:
    sql_upper = sql.upper()
    return not any(kw in sql_upper for kw in FORBIDDEN_KEYWORDS)

def run_text2sql(question: str):
    schema = get_schema_description(conn)
    sql = text_to_sql(question, schema)

    if not is_safe_sql(sql):
        return "Query blocked for safety reasons."

    results = conn.execute(sql).fetchall()
    return execute_and_explain(question, sql, results)
```
