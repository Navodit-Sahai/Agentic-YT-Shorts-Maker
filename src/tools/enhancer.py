"""
Step 1: Enhance Video Idea using LangChain + Groq
"""

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os


class IdeaEnhancer:
    def __init__(self, groq_api_key: str = None):
        """Initialize the Groq LLM and prompt template."""
        self.api_key = groq_api_key or os.getenv("GROQ_API_KEY")

        self.llm = ChatGroq(
            groq_api_key=self.api_key,
            model_name="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=100
        )

        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                (
                    "You are a creative video content strategist. "
                    "Enhance video ideas to make them more engaging and specific. "
                    "Output ONLY 20–30 words. Be concise and compelling."
                )
            ),
            ("user", "Video Idea: {idea}")
        ])

        self.chain = self.prompt | self.llm | StrOutputParser()

    def enhance(self, idea: str) -> str:
        """
        Enhance a raw video idea.

        Args:
            idea (str): Raw video idea from user.

        Returns:
            str: Enhanced 20–30 word description.
        """
        try:
            enhanced = self.chain.invoke({"idea": idea})
            return enhanced.strip()
        except Exception as e:
            print(f"Error enhancing idea: {e}")
            return idea 


