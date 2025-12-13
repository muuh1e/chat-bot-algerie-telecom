#!/usr/bin/env python3
"""
Retriever module: Execute a single query against the retrieval pipeline.

Usage:
    from Retriever import Retriever
    results = Retriever("internet pour gamers", 3)
    for json_str in results:
        print(json_str)
"""

import json
from pathlib import Path

from .pipeline import load_documents, RetrievalPipeline


def Retriever(query: str, K: int):
    """
    Execute a single query against the retrieval pipeline and return the
    top-K documents' full JSONs as a list of JSON-formatted strings.

    Usage:
        results = Retriever("internet pour gamers", 3)
        for i, js in enumerate(results, 1):
            obj = json.loads(js)
            print(f"Doc {i}: {obj.get('document_id')} - {obj.get('metadata',{}).get('title_fr')}")

    Args:
        query (str): Search query in French or Arabic
        K (int): Number of top results to return

    Returns:
        list[str]: List of JSON-formatted strings, each representing a full document.
                   Each JSON has 'document_id', 'metadata', 'offer_core', etc.
    """
    # Resolve path to individual_docs folder relative to this file
    data_dir = Path(__file__).resolve().parent / 'individual_docs'

    # Load documents and initialize retrieval pipeline (dense disabled for speed)
    docs = load_documents(str(data_dir))
    pipeline = RetrievalPipeline(docs=docs, use_dense=False)

    # Execute search query
    result = pipeline.search(query, top_k=K)

    # Extract retrieved documents from result
    retrieved = result.get('retrieved_documents', [])

    # Build organized output for each retrieved document
    organized = []
    for rank, doc_item in enumerate(retrieved, start=1):
        # Score and layer info may live on the doc_item
        score = float(doc_item.get('score', 0.0)) if doc_item.get('score') is not None else 0.0
        layer = doc_item.get('layer', doc_item.get('source', 'sparse'))

        # Full document JSON (original)
        full_doc = doc_item.get('full_document_json') or doc_item.get('document') or doc_item

        # Defensive extraction of common fields
        document_id = full_doc.get('document_id') if isinstance(full_doc, dict) else None
        metadata = full_doc.get('metadata') if isinstance(full_doc, dict) else None
        title_fr = None
        title_ar = None
        if isinstance(metadata, dict):
            title_fr = metadata.get('title_fr') or metadata.get('title')
            title_ar = metadata.get('title_ar')

        entry = {
            'rank': rank,
            'score': score,
            'layer': layer,
            'document_id': document_id,
            'title_fr': title_fr,
            'title_ar': title_ar,
            'metadata': metadata,
            'full_document': full_doc
        }

        organized.append(json.dumps(entry, ensure_ascii=False))

    # Format the list of JSON strings into a single string for LLM consumption
    if not organized:
        return "No relevant documents found."
    
    # Join all document JSONs with separators for clarity
    context_str = f"Retrieved {len(organized)} documents for query: '{query}'\n\n"
    for i, doc_json_str in enumerate(organized, 1):
        context_str += f"=== Document {i} ===\n{doc_json_str}\n\n"
    
    return context_str