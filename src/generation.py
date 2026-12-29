from __future__ import annotations

import base64
import os
import sys
from io import BytesIO
from pathlib import Path
from typing import Any, Iterable

# Environment variables and model integrations.
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from PIL import Image

# ---------------------------------------------------------------------
# Project setup
# ---------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

load_dotenv(PROJECT_ROOT / ".env")

# Project exceptions and logging are imported after the project root is configured.
from exception.custom_exception import DocumentPortalException
from logger.custom_logger import CustomLogger
# from prompt_library.prompt import (
#     GENERATION_SMOKE_TEST_QUERY,
#     MULTIMODAL_RAG_SYSTEM_PROMPT,
#     format_multimodal_rag_user_prompt,
#     format_retrieved_image_evidence_prompt,
# )
from src.retriever import MultimodelQdrantRetriever

logger = CustomLogger().get_logger(__name__)


class MultimodelRAGGenerator:
    def __init__(self):
        # Initialize the generator with necessary configurations
        pass

    def _validate_config(self):
        # Validate the configuration for the generator
        pass

    def _image_to_data_url(self):
        # Convert images to data URLs for embedding
        pass

    def _source_label(self):
        # Generate a source label for the retrieved content
        pass

    def _prepare_context(self):
        # Prepare the context for the RAG generation
        pass

    def _build_messages(self):
        # Build the messages for the RAG generation
        pass

    def _extract_response_text(self):
        # Extract the response text from the RAG generation
        pass

    def _usage_metadata(self):
        # Generate usage metadata for the RAG generation
        pass

    def generate(self):
        # Implement the RAG generation logic
        pass

    def answer_question(self):
        # Implement the logic to answer questions using RAG
        pass





# Structure:-
# class MultimodelRAGGenerator:
#     def __init__(self):
#         # Initialize the generator with necessary configurations
#         pass

#     def _validate_config(self):
#         # Validate the configuration for the generator
#         pass

#     def _image_to_data_url(self,image: Any) -> str:
#         # Convert images to data URLs for embedding
#         pass

#     def _source_label(self):
#         # Generate a source label for the retrieved content
#         pass

#     def _prepare_context(self):
#         # Prepare the context for the RAG generation
#         pass

#     def _build_messages(self):
#         # Build the messages for the RAG generation
#         pass

#     def _extract_response_text(self, response: Any) -> str:
#         # Extract the response text from the RAG generation
#         pass

#     def _usage_metadata(self):
#         # Generate usage metadata for the RAG generation
#         pass

#     def generate(self):
#         # Implement the RAG generation logic
#         pass

#     def answer_question(self):
#         # Implement the logic to answer questions using RAG
#         pass
