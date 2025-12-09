import uuid
from datetime import datetime
from typing import List, Dict, Any
from ..models.textbook import Textbook
from ..models.chapter import Chapter
from ..models.exercise import Exercise
from ..models.mcq import MCQ
from ..models.glossary_term import GlossaryTerm
from sqlalchemy.orm import Session
import json
import os
import logging

logger = logging.getLogger(__name__)

class TextbookGenerationService:
    def __init__(self, db_session: Session):
        self.db = db_session

    def generate_textbook(self, title: str, description: str, chapters_data: List[Dict],
                         include_exercises: bool = True, include_mcqs: bool = True,
                         include_glossary: bool = True) -> Dict[str, Any]:
        """
        Generate a complete textbook with all components
        """
        try:
            # Create textbook entry
            textbook_id = str(uuid.uuid4())
            textbook = Textbook(
                id=textbook_id,
                title=title,
                description=description,
                author_id="system",  # This would come from authenticated user in real implementation
                is_published=False
            )
            self.db.add(textbook)
            self.db.commit()

            # Process each chapter
            for chapter_data in chapters_data:
                chapter_id = str(uuid.uuid4())

                # Create chapter
                chapter = Chapter(
                    id=chapter_id,
                    textbook_id=textbook_id,
                    title=chapter_data.get("title", ""),
                    content=chapter_data.get("content", ""),
                    learning_outcomes=chapter_data.get("learning_outcomes", []),
                    chapter_number=chapter_data.get("chapter_number", 0)
                )
                self.db.add(chapter)

                # Create exercises if requested
                if include_exercises and "exercises" in chapter_data:
                    for exercise_data in chapter_data["exercises"]:
                        exercise_id = str(uuid.uuid4())
                        exercise = Exercise(
                            id=exercise_id,
                            chapter_id=chapter_id,
                            title=exercise_data.get("title", ""),
                            description=exercise_data.get("description", ""),
                            difficulty_level=exercise_data.get("difficulty_level", "medium")
                        )
                        self.db.add(exercise)

                # Create MCQs if requested
                if include_mcqs and "mcqs" in chapter_data:
                    for mcq_data in chapter_data["mcqs"]:
                        mcq_id = str(uuid.uuid4())
                        mcq = MCQ(
                            id=mcq_id,
                            chapter_id=chapter_id,
                            question=mcq_data.get("question", ""),
                            options=mcq_data.get("options", []),
                            correct_answer=mcq_data.get("correct_answer", ""),
                            explanation=mcq_data.get("explanation", "")
                        )
                        self.db.add(mcq)

                # Create glossary terms if requested
                if include_glossary and "glossary" in chapter_data:
                    for term_data in chapter_data["glossary"]:
                        term_id = str(uuid.uuid4())
                        glossary_term = GlossaryTerm(
                            id=term_id,
                            chapter_id=chapter_id,
                            term=term_data.get("term", ""),
                            definition=term_data.get("definition", "")
                        )
                        self.db.add(glossary_term)

            self.db.commit()

            # Generate Docusaurus structure
            self._generate_docusaurus_structure(textbook_id, title, chapters_data)

            return {
                "textbook_id": textbook_id,
                "title": title,
                "status": "completed",
                "download_url": f"/api/textbooks/{textbook_id}/download"
            }
        except Exception as e:
            logger.error(f"Error generating textbook: {e}", exc_info=True)
            self.db.rollback()
            raise e

    def _generate_docusaurus_structure(self, textbook_id: str, title: str, chapters_data: List[Dict]):
        """
        Generate Docusaurus structure with /docs, sidebar.js, docusaurus.config.js
        """
        try:
            # Create docs directory structure
            docs_path = f"docs/docs/{textbook_id}"
            os.makedirs(docs_path, exist_ok=True)

            # Create each chapter as a markdown file
            for chapter_data in chapters_data:
                chapter_number = chapter_data.get("chapter_number", 0)
                chapter_title = chapter_data.get("title", "").replace(" ", "-").lower()
                chapter_file = f"{chapter_number:02d}-{chapter_title}.md"

                # Generate chapter content with all components
                chapter_content = f"""---
sidebar_position: {chapter_number}
---

# {chapter_data.get("title", "")}

{chapter_data.get("content", "")}

## Learning Outcomes

{self._format_learning_outcomes(chapter_data.get("learning_outcomes", []))}

## Exercises

{self._format_exercises(chapter_data.get("exercises", []) if "exercises" in chapter_data else [])}

## Multiple Choice Questions

{self._format_mcqs(chapter_data.get("mcqs", []) if "mcqs" in chapter_data else [])}

## Glossary

{self._format_glossary(chapter_data.get("glossary", []) if "glossary" in chapter_data else [])}

"""
                with open(os.path.join(docs_path, chapter_file), "w", encoding="utf-8") as f:
                    f.write(chapter_content)

            logger.info(f"Docusaurus structure generated for textbook {textbook_id}")
        except Exception as e:
            logger.error(f"Error generating Docusaurus structure: {e}", exc_info=True)
            raise e

    def _format_learning_outcomes(self, outcomes: List[str]) -> str:
        """Format learning outcomes as markdown"""
        if not outcomes:
            return "*No learning outcomes defined*"

        formatted = ""
        for outcome in outcomes:
            formatted += f"- {outcome}\n"
        return formatted

    def _format_exercises(self, exercises: List[Dict]) -> str:
        """Format exercises as markdown"""
        if not exercises:
            return "*No exercises defined*"

        formatted = ""
        for i, exercise in enumerate(exercises, 1):
            formatted += f"### Exercise {i}: {exercise.get('title', '')}\n\n"
            formatted += f"{exercise.get('description', '')}\n\n"
            formatted += f"**Difficulty**: {exercise.get('difficulty_level', 'medium')}\n\n"
        return formatted

    def _format_mcqs(self, mcqs: List[Dict]) -> str:
        """Format MCQs as markdown"""
        if not mcqs:
            return "*No MCQs defined*"

        formatted = ""
        for i, mcq in enumerate(mcqs, 1):
            formatted += f"### MCQ {i}\n\n"
            formatted += f"**Question**: {mcq.get('question', '')}\n\n"
            formatted += "**Options**:\n"
            for j, option in enumerate(mcq.get('options', []), 1):
                formatted += f"{j}. {option}\n"
            formatted += f"\n**Correct Answer**: {mcq.get('correct_answer', '')}\n"
            if mcq.get('explanation'):
                formatted += f"**Explanation**: {mcq.get('explanation')}\n"
            formatted += "\n"
        return formatted

    def _format_glossary(self, glossary: List[Dict]) -> str:
        """Format glossary as markdown"""
        if not glossary:
            return "*No glossary terms defined*"

        formatted = ""
        for term_data in glossary:
            formatted += f"- **{term_data.get('term', '')}**: {term_data.get('definition', '')}\n"
        return formatted