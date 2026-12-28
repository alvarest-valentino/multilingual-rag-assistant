# Project Scope

| Field | Details |
| --- | --- |
| Project | Multilingual Knowledge Assistant |
| Version | 0.1 |
| Status | Planning |
| Target completion | February 4, 2027 |
| Project type | Personal software engineering project |
| Primary language | Python |

## 1. Problem Statement

International students studying in China often need to find information in university documents written in Chinese. Relevant information may be distributed across multiple documents, making it difficult to locate and verify specific answers.

Language barriers introduce additional difficulties. An international student may understand the general content of a document but struggle with administrative terminology, institution-specific expressions or formal written Chinese.

General-purpose language models, such as ChatGPT and Gemini, may provide incorrect or outdated information when answering questions about institution-specific procedures, particularly when they lack access to the relevant source documents.

This project investigates how retrieval-augmented generation (RAG) can help international students access information across languages while allowing them to verify generated answers against the original documents.

## 2. Target Users

The primary target users are international students who need to access information contained in university documents.

Version 0.1 will support questions and answers in three languages:

- Indonesian (Bahasa Indonesia)
- Chinese (Simplified Chinese)
- English

Users should be able to ask questions in a different language from the original source document.

Support for additional languages is outside the scope of version 0.1.

## 3. Project Objectives

The primary objective is to develop a lightweight multilingual question-answering application that retrieves relevant passages from a curated document collection, generates answers in the requested language and provides traceable references to the original sources.

The project has the following technical objectives:

1. Implement a document ingestion and indexing pipeline.
2. Implement and compare lexical, dense and hybrid retrieval methods.
3. Investigate retrieval performance across different languages.
4. Integrate an external large language model (LLM) API for evidence-grounded answer generation.
5. Provide verifiable citations for generated answers.
6. Handle insufficient evidence, ambiguous questions and technical failures appropriately.
7. Develop a maintainable backend service with automated tests and reproducible installation instructions.

The project will also evaluate the trade-offs between retrieval quality, computational cost, response latency and implementation complexity.

## 4. Example User Scenarios

### 4.1 Cross-language question answering

A student asks in Indonesian:

> Bagaimana cara melaporkan kerusakan fasilitas asrama?

English translation:

> How do I report damaged dormitory facilities?

The relevant instructions are available in a Chinese dormitory management document.

The application should:

1. Retrieve the relevant Chinese passages.
2. Generate an answer in Indonesian.
3. Display the document title and relevant section.
4. Allow the student to inspect the original Chinese passage.

### 4.2 Exact-match retrieval

A student asks in English:

> What are the registration requirements mentioned in notice XDU-2027-042?

The application should prioritize passages containing the specified notice identifier and retrieve the relevant registration requirements.

This scenario evaluates the ability of the retrieval system to handle exact identifiers, which may be important in administrative documents.

The notice identifier above is fictional and is provided for illustration only.

### 4.3 Insufficient evidence

A student asks:

> Will the university increase the international student scholarship allowance next year?

If the available documents contain no information supporting an answer, the application should explicitly indicate that the question cannot be answered using the current knowledge base.

The application should not speculate about future university decisions.

### 4.4 Ambiguous questions

A student asks:

> When is the application deadline?

If the knowledge base contains multiple application procedures with different deadlines, the application should request clarification.

For example:

> Are you referring to the scholarship application, dormitory application or course registration deadline?

### 4.5 Technical failure

A student submits a valid question, but the external LLM provider fails to respond within the configured timeout.

The application should return an appropriate service error and allow the user to retry.

A technical failure must not be presented as insufficient evidence.

## 5. System Architecture

The application will consist of two main workflows:

- Offline document ingestion and indexing.
- Online retrieval and answer generation.

### 5.1 Offline document ingestion and indexing

```mermaid
flowchart TD
    A[Permitted source documents] --> B[Document parser]
    B --> C[Text normalization]
    C --> D[Chunking and metadata extraction]
    D --> E[BM25 indexing]
    D --> F[Multilingual embedding generation]
    E --> G[Lexical index]
    F --> H[Dense vector index]
```

The offline pipeline prepares documents for retrieval before users submit questions.

Documents will be processed into smaller passages containing sufficient contextual information for retrieval and answer generation.

Each passage will retain its relationship to the original source document.

The lexical and dense indexes will be built from the same collection of passages to support a controlled comparison between retrieval methods.

### 5.2 Online retrieval and answer generation

```mermaid
flowchart TD
    A[User question] --> B[Request validation]
    B --> C[BM25 retrieval]
    B --> D[Dense retrieval]
    C --> E[Reciprocal Rank Fusion]
    D --> E
    E --> F[Top-k evidence passages]
    F --> G{Evidence available?}
    G -->|No| H[Insufficient evidence response]
    G -->|Yes| I[Grounded LLM generation]
    I --> J[Response and citation validation]
    J --> K[Answer, citations or clarification]
```

The diagram illustrates the proposed hybrid retrieval workflow.

The system will also support standalone BM25 and dense retrieval for evaluation and comparison.

The application will retrieve candidate passages, select relevant evidence and provide the selected passages to the LLM.

The LLM will be instructed to generate an answer using the supplied evidence and to indicate when the evidence is insufficient.

The backend will validate the response structure and citation identifiers before returning the result to the user.

The final default retrieval method will be selected based on experimental results.

### 5.3 Design principles

The application will follow the following principles:

- Separate document processing, retrieval and generation responsibilities.
- Keep retrieval methods independently testable.
- Minimize unnecessary external API calls.
- Prefer deterministic processing where generative AI is unnecessary.
- Keep provider-specific implementation details isolated.
- Preserve traceability between generated answers and source documents.
- Introduce additional components only when they address an identified requirement or measured limitation.

## 6. Functional Requirements

### FR-01: Document ingestion

The system shall:

- Load documents from a controlled local collection.
- Extract and normalize document text.
- Split documents into searchable passages.
- Preserve document titles, section identifiers and source locations.
- Assign stable identifiers to individual passages.
- Retain the original passage text for citation purposes.
- Detect or prevent duplicate ingestion of unchanged documents.
- Support rebuilding the search indexes.

Initial document support will prioritize:

- Plain text files (.txt)
- Markdown files (.md)
- Text-based PDF files (.pdf)

Scanned PDFs requiring optical character recognition are excluded from version 0.1.

### FR-02: Document retrieval

The system shall implement three retrieval strategies:

1. BM25 lexical retrieval.
2. Multilingual dense embedding retrieval.
3. Hybrid retrieval using Reciprocal Rank Fusion (RRF).

All three retrieval strategies shall be evaluated using the same document collection, passage boundaries and labelled evaluation questions.

Each retrieval method shall return ranked passages with stable passage identifiers and associated source metadata.

#### FR-02.1: BM25 lexical retrieval

BM25 will serve as the lexical retrieval baseline.

BM25 ranks passages using query-term matching, term frequency, inverse document frequency and document length normalization.

Reasons for selecting BM25:

- Low computational requirements.
- No neural model training requirement.
- Relatively transparent ranking behavior.
- Suitability for exact terminology, document identifiers, course codes and administrative expressions.
- Established baseline for evaluating more complex retrieval methods.

Expected limitations:

- Limited ability to retrieve semantically similar passages without shared vocabulary.
- Limited cross-language retrieval capability.
- Sensitivity to tokenization and text preprocessing.

Language-appropriate tokenization will be considered, particularly for Chinese documents, where word boundaries are not explicitly represented by spaces.

#### FR-02.2: Multilingual dense retrieval

Dense retrieval will use a pretrained multilingual embedding model to represent questions and document passages as numerical vectors.

Relevant passages will be retrieved using vector similarity.

Reasons for selecting dense retrieval:

- Ability to represent semantic relationships between questions and documents.
- Potential improvement in retrieving paraphrased information.
- Support for cross-language retrieval.
- Reduced dependence on exact vocabulary matching.

Expected limitations:

- Additional computational and memory requirements.
- Dependence on the quality of the embedding model.
- Potential weaknesses when retrieving exact identifiers or numerical information.
- Possible differences in retrieval quality across languages.

The embedding model will be selected based on multilingual coverage, accessibility, inference cost and compatibility with available hardware.

#### FR-02.3: Hybrid retrieval using Reciprocal Rank Fusion

Hybrid retrieval will combine the ranked results of BM25 and dense retrieval using Reciprocal Rank Fusion (RRF).

BM25 and dense retrieval produce scores on different numerical scales. RRF combines their ranking positions without requiring the raw scores to be directly comparable.

The RRF score for a passage is defined as:

$$
\operatorname{RRF}(d)
=
\sum_{r \in R}
\frac{1}{k+\operatorname{rank}_r(d)}
$$

Where:

- $d$ represents a candidate passage.
- $R$ represents the collection of retrieval rankings.
- $\operatorname{rank}_r(d)$ represents the one-based position of passage $d$ in ranking $r$.
- $k$ represents a configurable rank constant.

A passage that does not appear in a particular ranking receives no contribution from that ranking.

The initial rank constant will be set to 60.

Reasons for selecting RRF:

- Ability to combine lexical and semantic retrieval results.
- No additional model training requirement.
- No additional LLM API calls.
- Relatively low implementation complexity.
- No requirement to directly normalize incompatible retrieval scores.

Expected limitations:

- Fusion may introduce irrelevant passages from a weaker retrieval method.
- Ranking quality may depend on the candidate retrieval depth and rank constant.
- Hybrid retrieval requires executing both retrieval methods.
- Improvements over standalone retrieval are not guaranteed.

The application shall support configurable candidate retrieval depth and final output size.

The initial implementation will retrieve up to 20 candidate passages from each method and return the top five passages after fusion.

Passages will be merged using their unique passage identifiers. Duplicate passages shall not appear multiple times in the final ranking.

### FR-03: Answer generation

The system shall:

- Accept a user question and requested answer language.
- Retrieve relevant evidence passages.
- Construct a prompt containing the user question and selected evidence.
- Send the prompt to one configured LLM API.
- Generate a concise answer in the requested language.
- Instruct the model to restrict factual claims to the supplied evidence.
- Allow the model to indicate insufficient evidence or request clarification.

The application will initially use a single-turn question-answering workflow.

Persistent conversation history and autonomous tool execution are outside the scope of version 0.1.

### FR-04: Source citations

The system shall:

- Include references to supporting passages.
- Display the original source text.
- Provide document titles and relevant section or page information.
- Provide source URLs where available.
- Validate that returned citation identifiers belong to the retrieved evidence.
- Prevent fabricated citation identifiers from being displayed as valid references.

The backend shall resolve citation metadata from stored document records rather than relying on the LLM to generate source titles or URLs.

Citation identifier validation alone does not establish that an answer is factually supported. Citation correctness and evidence support will also be assessed during evaluation.

### FR-05: Insufficient evidence and clarification

When the retrieved evidence does not sufficiently support an answer, the system shall return an explicit insufficient-evidence response.

When a question is ambiguous and multiple interpretations are possible, the system should request clarification.

The application shall distinguish between:

- A supported answer.
- Insufficient evidence.
- A question requiring clarification.
- A technical service failure.

The application shall not treat the presence of retrieved passages as sufficient proof that a question can be answered.

Any retrieval score thresholds introduced during development must be justified through evaluation rather than selected arbitrarily.

### FR-06: Backend API

The application shall expose the following endpoints:

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/health` | Check service and index readiness |
| POST | `/chat` | Submit a question and receive an answer with sources |

Document ingestion shall initially be handled through a command-line interface.

#### Example request

```json
{
  "question": "Bagaimana cara melaporkan kerusakan fasilitas asrama?",
  "language": "id"
}
```

#### Example supported response

The following example uses fictional document content.

```json
{
  "status": "supported",
  "answer": "Kerusakan fasilitas asrama dapat dilaporkan melalui bagian layanan asrama.",
  "language": "id",
  "citations": [
    {
      "chunk_id": "doc003_sec02_chunk01",
      "document_title": "宿舍管理指南",
      "section": "设施报修",
      "text": "宿舍设施损坏可向宿舍服务中心报修。"
    }
  ]
}
```

#### Example insufficient-evidence response

```json
{
  "status": "insufficient_evidence",
  "answer": "Dokumen yang tersedia tidak memberikan informasi yang cukup untuk menjawab pertanyaan ini.",
  "language": "id",
  "citations": []
}
```

#### HTTP response behavior

| Status code | Meaning |
| --- | --- |
| 200 | Request processed successfully, including valid abstention or clarification |
| 422 | Invalid request structure or unsupported input |
| 429 | Application-level request rate limit exceeded |
| 500 | Unexpected internal application error |
| 502 | Invalid or failed response from an upstream provider |
| 503 | Required service or resource temporarily unavailable |
| 504 | Upstream provider timeout |

The API shall return structured error responses without exposing internal credentials, stack traces or sensitive configuration details.

### FR-07: User interface

A minimal interface should allow users to:

- Enter a question.
- Select an answer language.
- Read the generated answer.
- Inspect supporting sources.
- Identify insufficient-evidence responses.
- Distinguish technical errors from valid application responses.

The user interface will be implemented after the backend, retrieval pipeline and core tests are functional.

The interface is a demonstration component and is not intended to be a production frontend.

## 7. Non-Functional Requirements

### 7.1 Reliability

The application shall:

- Validate incoming requests.
- Reject empty or malformed questions.
- Handle missing configuration.
- Handle API timeouts and rate limits.
- Handle invalid provider responses.
- Handle empty retrieval results.
- Validate citation identifiers.
- Return meaningful error messages.

Automatic retries will be limited to appropriate transient failures and shall use bounded retry attempts.

### 7.2 Maintainability

The application shall:

- Organize functionality into separate Python modules.
- Use clear function names and type hints.
- Keep provider-specific logic isolated.
- Separate retrieval methods from answer generation.
- Avoid unnecessary framework dependencies.
- Maintain automated tests for core functionality.
- Use Git to track meaningful implementation changes.

### 7.3 Performance

The application shall:

- Support retrieval on the available local hardware.
- Avoid recomputing document embeddings for every query.
- Store reusable indexes locally.
- Record retrieval latency separately from generation latency.
- Minimize unnecessary LLM API requests.

Performance targets will be established after measuring the initial implementation on the available hardware.

### 7.4 Security and Privacy

The application shall:

- Store API credentials in environment variables.
- Exclude secrets from version control.
- Avoid logging sensitive user information.
- Use only permitted documents.
- Validate user input before processing.
- Treat retrieved document content as untrusted data.
- Prevent instructions embedded in retrieved documents from being treated as application-level instructions.
- Avoid sending confidential or personal information to external model providers.

### 7.5 Reproducibility

The application shall:

- Document installation and configuration.
- Record dependency versions.
- Record the embedding model and LLM versions where available.
- Provide sample documents and example requests.
- Provide a reproducible evaluation script.
- Allow automated tests to run without paid API calls.
- Record relevant evaluation parameters and configuration settings.

## 8. Proposed Technology Stack

| Component | Technology |
| --- | --- |
| Programming language | Python |
| Backend | FastAPI |
| Data validation | Pydantic |
| Lexical retrieval | BM25 |
| Dense retrieval | Multilingual embedding model |
| Vector similarity | Cosine similarity |
| Hybrid retrieval | Reciprocal Rank Fusion |
| LLM | One accessible API provider |
| Testing | pytest |
| Version control | Git and GitHub |
| Storage | Local files |
| Optional database | SQLite |
| Optional interface | Streamlit |
| Optional packaging | Docker |

The specific LLM provider and embedding model will be selected after verifying accessibility, cost, language coverage and performance.

The initial implementation will prioritize CPU-compatible local retrieval without requiring a dedicated GPU or a separately managed vector database.

## 9. Non-Goals

The following features are outside the scope of version 0.1:

- Training a large language model from scratch.
- Fine-tuning an existing language model.
- Multi-agent orchestration.
- Autonomous internet browsing.
- Voice recognition or speech synthesis.
- Image-based document understanding and OCR.
- User registration and authentication.
- Persistent conversation memory.
- Complex frontend development.
- Distributed systems and Kubernetes.
- Production-scale vector database infrastructure.
- Official university administrative services.
- Cross-encoder reranking.
- Automatic query translation and rewriting.

Additional features will only be considered after the core application meets its acceptance criteria.

## 10. Data Scope

### 10.1 Development corpus

Development will begin with 4–6 clearly labelled synthetic documents covering common campus services.

Potential document topics include:

- Dormitory management.
- Library services.
- Campus card replacement.
- Scholarship applications.
- Campus transportation.
- Course registration.

These documents will be used to develop and test the ingestion, retrieval and generation pipelines.

### 10.2 Final demonstration corpus

The final demonstration should preferably contain 8–12 permitted public documents.

A clearly declared synthetic collection may be used if suitable public documents are unavailable.

The corpus should contain enough distinct passages and plausible distractors to meaningfully evaluate retrieval performance.

### 10.3 Document metadata

Where available, each source document shall retain the following metadata:

- Unique document identifier.
- Document title.
- Issuing organization.
- Source language.
- Source URL or local reference.
- Publication or update date.
- Retrieval date.
- Section or page information.
- Document type.
- Synthetic or real document indicator.

### 10.4 Data restrictions

Private university records, personal student information and confidential administrative documents are excluded.

The application is an independent student project and is not affiliated with or endorsed by Xidian University.

Generated answers must not be presented as official university policy or authoritative administrative advice.

## 11. Evaluation Plan

### 11.1 Evaluation dataset

Prepare 30 manually labelled evaluation questions:

| Question language | Number of questions |
| --- | ---: |
| Indonesian | 10 |
| Chinese | 10 |
| English | 10 |
| Total | 30 |

The evaluation set shall include:

- Answerable questions.
- Unanswerable questions.
- Questions requiring cross-language retrieval.
- Questions using different wording from the source.
- Questions containing exact identifiers.
- Ambiguous questions requiring clarification.

Each evaluation record should include:

- Question identifier.
- Question text.
- Question language.
- Source language.
- Expected response type.
- Expected source document.
- Expected passage identifier or identifiers.
- Expected answer or key supporting facts.
- Query category.

The evaluation set will be labelled before running the final comparison.

Development examples used for debugging or parameter selection should be kept separate from the final evaluation set.

### 11.2 Retrieval experiments

Three retrieval methods will be compared.

| Experiment | Retrieval strategy | Purpose |
| --- | --- | --- |
| E1 | BM25 | Establish a lexical baseline |
| E2 | Multilingual dense retrieval | Evaluate semantic and cross-language retrieval |
| E3 | Hybrid retrieval with RRF | Evaluate whether combining rankings improves retrieval |

All experiments shall use the same:

- Document collection.
- Passage boundaries and identifiers.
- Evaluation questions.
- Gold relevance labels.
- Final retrieval depth.

Retrieval results will be evaluated at the passage level.

The standalone retrieval methods will return their five highest-ranked passages. Hybrid retrieval will combine the candidate rankings and return the five highest-ranked fused passages.

### 11.3 Retrieval metrics

#### Recall@5

Recall@5 measures the proportion of relevant passages retrieved within the top five results.

$$
\operatorname{Recall@5}(q)
=
\frac{|R_q \cap T_q^5|}{|R_q|}
$$

Where:

- $R_q$ is the set of relevant passages for question $q$.
- $T_q^5$ is the set of the five highest-ranked retrieved passages.

When exactly one relevant passage exists, Recall@5 is equivalent to whether that passage appears within the top five results.

#### Mean Reciprocal Rank (MRR@5)

MRR@5 measures how highly the first relevant passage appears in the retrieved results.

$$
\operatorname{MRR@5}
=
\frac{1}{N}
\sum_{i=1}^{N}
\begin{cases}
\frac{1}{r_i}, & r_i \leq 5 \\
0, & \text{otherwise}
\end{cases}
$$

Where:

- $N$ is the number of answerable evaluation questions.
- $r_i$ is the rank of the first relevant passage for question $i$.

Questions without relevant passages will be excluded from retrieval Recall@5 and MRR@5 calculations and evaluated separately for appropriate abstention or clarification.

### 11.4 Retrieval result template

| Metric | BM25 | Dense | Hybrid RRF |
| --- | --- | --- | --- |
| Recall@5 | TBD | TBD | TBD |
| MRR@5 | TBD | TBD | TBD |
| Chinese Recall@5 | TBD | TBD | TBD |
| English Recall@5 | TBD | TBD | TBD |
| Indonesian Recall@5 | TBD | TBD | TBD |
| Cross-language Recall@5 | TBD | TBD | TBD |
| Exact-match Recall@5 | TBD | TBD | TBD |
| Average retrieval latency | TBD | TBD | TBD |

Results will be populated only after the evaluation has been conducted.

### 11.5 Answer evaluation

Generated answers will be manually evaluated using the following criteria:

| Criterion | Evaluation question |
| --- | --- |
| Factual correctness | Does the answer agree with the source document? |
| Evidence support | Is each material claim supported by the retrieved passages? |
| Citation correctness | Does each citation refer to an appropriate supporting passage? |
| Abstention | Does the system avoid answering unsupported questions? |
| Clarification | Does the system request additional information when necessary? |
| Language correctness | Is the answer written accurately in the requested language? |

An answer will not be considered fully supported simply because it contains a valid citation identifier.

### 11.6 Engineering evaluation

The following engineering characteristics will be assessed:

- Retrieval latency.
- End-to-end response latency.
- API failure handling.
- Memory consumption where measurable.
- Reproducible installation.
- Automated test results.
- API usage cost where available.

### 11.7 Failure analysis

Observed failures will be classified into the following categories:

| Failure category | Description |
| --- | --- |
| Document extraction failure | Required information was not extracted correctly |
| Chunking failure | Required context was separated across passages |
| Lexical retrieval failure | Relevant passages were missed due to vocabulary differences |
| Semantic retrieval failure | Dense retrieval ranked irrelevant passages above relevant ones |
| Fusion failure | Combining rankings reduced retrieval quality |
| Generation failure | The LLM generated an incorrect or unsupported answer |
| Citation failure | A citation was invalid or did not support the associated claim |
| Language failure | The response used an incorrect language or inaccurate translation |
| Incorrect abstention | The system declined an answerable question |
| Unsupported answer | The system answered a question without sufficient evidence |
| Service failure | The external provider or application failed to process the request |

At least one meaningful failure will be documented with its reproduction steps, identified cause, implemented fix and regression test.

### 11.8 Evaluation limitations

The initial evaluation dataset is intended for engineering validation and comparison.

Due to its limited size, the evaluation will not be used to make broad claims about the general superiority of any retrieval method.

Any performance conclusions will be restricted to the evaluated corpus, questions and implementation configuration.

## 12. Definition of Done

The project will be considered complete for version 0.1 when the following conditions have been satisfied.

### Document processing

- [ ] Documents can be ingested and indexed.
- [ ] Retrieved passages have stable source identifiers.
- [ ] Original source passages can be inspected.
- [ ] Duplicate ingestion is handled correctly.

### Retrieval

- [ ] BM25 retrieval is functional.
- [ ] Multilingual dense retrieval is functional.
- [ ] Hybrid retrieval using RRF is functional.
- [ ] All three retrieval methods have been evaluated using the same dataset.
- [ ] Retrieval results and limitations are documented.

### Answer generation

- [ ] A real LLM API is integrated.
- [ ] Answers provide verifiable citations.
- [ ] Unsupported questions trigger an appropriate response.
- [ ] Ambiguous questions can trigger clarification requests.
- [ ] All three supported languages have been evaluated.

### Software engineering

- [ ] The backend API accepts and validates requests.
- [ ] Malformed requests are handled appropriately.
- [ ] Provider failures and timeouts are handled appropriately.
- [ ] Automated tests pass without live API credentials.
- [ ] No credentials or confidential information are committed to the repository.
- [ ] At least one actual failure has been documented and addressed through a regression test.

### Delivery

- [ ] The repository can be cloned and installed in a clean environment using the README.
- [ ] Dependency versions are documented.
- [ ] Example requests and responses are provided.
- [ ] Evaluation results can be reproduced using a documented procedure.
- [ ] A working demonstration is available.
- [ ] Project limitations and data sources are documented.

## 13. Project Constraints

The project will be developed under the following constraints:

- Concurrent master's research and internship applications.
- Limited computing resources.
- Preference for CPU-compatible local retrieval.
- Limited paid API usage.
- Potential changes in API accessibility between China and Indonesia.
- Target completion by February 4, 2027.

Core functionality, testing and documentation will take priority over optional features.

## 14. Future Work

Potential improvements after version 0.1 include:

- Cross-encoder reranking.
- Additional document formats.
- Query translation and expansion.
- Larger multilingual evaluation datasets.
- Containerized deployment.
- Retrieval performance optimization.
- Conversation history.
- Advanced document parsing.

These improvements are not required for the initial release.
