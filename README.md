# Multilingual Knowledge Assistant

A multilingual retrieval-augmented generation (RAG) application for accessing and verifying information in university documents.

**Project status:** Planning — version 0.1

## Overview

International students studying in China often need to find information across multiple university documents written in Chinese. Language barriers and institution-specific terminology can make this process difficult.

This project aims to develop a question-answering application that allows users to ask questions in Indonesian, Chinese or English and receive answers supported by references to the original documents.

The project will also investigate how different retrieval methods perform in multilingual and cross-language scenarios.

## Planned Features

- Document ingestion and indexing
- Multilingual question answering
- BM25 lexical retrieval
- Multilingual dense retrieval
- Hybrid retrieval using Reciprocal Rank Fusion (RRF)
- Source citations and original passage inspection
- Insufficient-evidence handling
- REST API
- Automated testing and retrieval evaluation

## Proposed Technology Stack

| Component | Technology |
| --- | --- |
| Language | Python |
| Backend | FastAPI |
| Data validation | Pydantic |
| Lexical retrieval | BM25 |
| Dense retrieval | Multilingual embeddings |
| Hybrid retrieval | Reciprocal Rank Fusion |
| Answer generation | LLM API |
| Testing | pytest |

## Development Roadmap

- [x] Define project scope and requirements
- [ ] Set up the development environment
- [ ] Implement the backend API
- [ ] Integrate the LLM provider
- [ ] Implement document ingestion
- [ ] Implement lexical and dense retrieval
- [ ] Implement hybrid retrieval
- [ ] Implement evidence-grounded answer generation
- [ ] Conduct multilingual evaluation
- [ ] Complete testing and documentation

## Documentation

- [Project Scope](docs/PROJECT_SCOPE.md)

## Disclaimer

This is an independent student project developed for educational and portfolio purposes.

It is not affiliated with or endorsed by Xidian University. Generated responses should not be treated as official university policy or administrative advice.
