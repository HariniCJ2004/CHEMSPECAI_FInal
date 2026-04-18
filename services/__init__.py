"""
Services package for ChemSpecAI.

Exposes Azure service wrappers:
  - openai_service: OpenAI embeddings and chat completions
  - blob_service: Azure Blob Storage operations
  - search_service: Azure Cognitive Search operations
"""

from . import openai_service
from . import blob_service
from . import search_service

__all__ = ['openai_service', 'blob_service', 'search_service']
