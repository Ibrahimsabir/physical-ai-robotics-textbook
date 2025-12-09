from typing import Dict, Any
from openai import OpenAI
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

class TranslationService:
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def translate_to_urdu(self, content: str) -> str:
        """
        Translate content to Urdu using OpenAI
        """
        try:
            # Create prompt for translation
            prompt = f"""
            Translate the following text to Urdu.
            Preserve the formatting and structure as much as possible.
            If there are code snippets or technical terms, keep them in English but provide Urdu explanation if needed.

            Text to translate:
            {content}

            Urdu translation:
            """

            # Generate translation using OpenAI
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional translator specializing in translating technical and educational content from English to Urdu. Preserve formatting and structure while translating."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2000,  # Adjust based on content length
                temperature=0.3
            )

            translated_content = response.choices[0].message.content
            return translated_content
        except Exception as e:
            logger.error(f"Error translating content to Urdu: {e}", exc_info=True)
            raise e

    def translate_content(self, content: str, target_language: str = "ur") -> Dict[str, Any]:
        """
        Translate content to the specified language
        """
        try:
            if target_language.lower() == "ur" or target_language.lower() == "urdu":
                translated_content = self.translate_to_urdu(content)
            else:
                # For now, only Urdu is supported
                # In a real implementation, you could support multiple languages
                raise ValueError(f"Translation to {target_language} is not currently supported. Only Urdu (ur) is supported.")

            return {
                "translated_content": translated_content,
                "language": target_language,
                "status": "completed"
            }
        except Exception as e:
            logger.error(f"Error translating content to {target_language}: {e}", exc_info=True)
            raise e