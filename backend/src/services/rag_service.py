import uuid
from typing import List, Dict, Any, Optional
from qdrant_client import QdrantClient
from qdrant_client.http import models
from openai import OpenAI
import os
from dotenv import load_dotenv
import logging
import json

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

class RAGService:
    def __init__(self):
        # Initialize Qdrant client
        self.qdrant_client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY")
        )

        # Initialize OpenAI client
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        # Create collection if it doesn't exist
        self._create_collection()

    def _create_collection(self):
        """Create Qdrant collection for textbook content if it doesn't exist"""
        try:
            # Check if collection exists
            self.qdrant_client.get_collection("textbook_content")
        except:
            # Create collection with appropriate settings
            self.qdrant_client.create_collection(
                collection_name="textbook_content",
                vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE),  # OpenAI embedding size
            )
            logger.info("Created Qdrant collection for textbook content")

    def embed_text(self, text: str) -> List[float]:
        """Generate embedding for text using OpenAI"""
        try:
            response = self.openai_client.embeddings.create(
                input=text,
                model="text-embedding-ada-002"
            )
            return response.data[0].embedding
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            raise e

    def store_textbook_content(self, textbook_id: str, chapter_id: str, content: str, metadata: Dict[str, Any] = None):
        """Store textbook content in Qdrant vector store"""
        try:
            # Generate embedding for the content
            embedding = self.embed_text(content)

            # Prepare point for Qdrant
            point = models.PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={
                    "textbook_id": textbook_id,
                    "chapter_id": chapter_id,
                    "content": content,
                    "metadata": metadata or {}
                }
            )

            # Store in Qdrant
            self.qdrant_client.upsert(
                collection_name="textbook_content",
                points=[point]
            )

            logger.info(f"Stored content for textbook {textbook_id}, chapter {chapter_id}")
        except Exception as e:
            logger.error(f"Error storing textbook content: {e}", exc_info=True)
            raise e

    def search_relevant_content(self, query: str, textbook_id: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Search for relevant content in the textbook based on query"""
        try:
            # Generate embedding for the query
            query_embedding = self.embed_text(query)

            # Search in Qdrant with textbook filter
            search_results = self.qdrant_client.search(
                collection_name="textbook_content",
                query_vector=query_embedding,
                query_filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="textbook_id",
                            match=models.MatchValue(value=textbook_id)
                        )
                    ]
                ),
                limit=limit
            )

            # Extract relevant content
            results = []
            for hit in search_results:
                results.append({
                    "content": hit.payload["content"],
                    "textbook_id": hit.payload["textbook_id"],
                    "chapter_id": hit.payload["chapter_id"],
                    "score": hit.score
                })

            return results
        except Exception as e:
            logger.error(f"Error searching for relevant content: {e}", exc_info=True)
            raise e

    def generate_answer(self, query: str, context: List[Dict[str, Any]]) -> str:
        """Generate answer based on query and context using OpenAI"""
        try:
            # Combine context into a single string
            context_text = "\n".join([item["content"] for item in context])

            # Create prompt for OpenAI
            prompt = f"""
            You are an educational assistant for a textbook on Physical AI & Humanoid Robotics.
            Answer the user's question based on the provided textbook content.

            Context from textbook:
            {context_text}

            User question: {query}

            Please provide a helpful and accurate answer based on the textbook content.
            If the information is not available in the context, say so clearly.
            """

            # Generate response using OpenAI
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an educational assistant for a textbook on Physical AI & Humanoid Robotics. Answer questions based on the provided textbook content."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.3
            )

            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Error generating answer: {e}", exc_info=True)
            raise e

    def answer_question(self, query: str, textbook_id: str) -> Dict[str, Any]:
        """Answer a question based on textbook content using RAG"""
        try:
            # Search for relevant content
            relevant_content = self.search_relevant_content(query, textbook_id)

            if not relevant_content:
                return {
                    "answer": "I couldn't find relevant information in the textbook to answer your question.",
                    "sources": []
                }

            # Generate answer based on context
            answer = self.generate_answer(query, relevant_content)

            # Return answer with sources
            sources = [item["chapter_id"] for item in relevant_content]

            return {
                "answer": answer,
                "sources": sources
            }
        except Exception as e:
            logger.error(f"Error answering question: {e}", exc_info=True)
            raise e