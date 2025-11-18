"""
STEP:4 Voiceover Enhancer – Stable Groq Version
"""

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from typing import List
import os, time, json
from dotenv import load_dotenv
load_dotenv()

class VoiceoverEnhancer:
    def __init__(self, groq_api_key=None):

        self.api_key = groq_api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("❌ Missing GROQ_API_KEY")

        self.llm = ChatGroq(
            groq_api_key=self.api_key,
            model_name="llama-3.1-8b-instant", 
            temperature=0.7,
            max_tokens=2000
        )

    def safe_invoke(self, messages):
        for attempt in range(5):
            try:
                return self.llm.invoke(messages)
            except Exception as e:
                print(f"\n⚠ Groq failed on attempt {attempt+1}: {e}")
                time.sleep(1)

        raise RuntimeError("❌ Groq failed 5 times continuously")

    def enhance_voiceovers(self, voiceovers: List[str], duration: int,topic: str):
        """
        Enhances each voiceover and keeps word-count per scene fixed.
        """

        scenes = len(voiceovers)
        seconds_per_scene = duration // scenes
        target_words = seconds_per_scene * 3  
        prompt = f"""
You are an expert cinematic storyteller.

Enhance each scene's voiceover of the topic {topic}. Make them flow like one continuous story.
Do NOT change scene order. Every scene must smoothly connect to the next.

Rules:
- Keep each scene around {target_words} words.
- Maintain the original meaning.
- Make narration emotional, cinematic, immersive.
- Return ONLY a JSON array of strings (each string = enhanced scene).

Input voiceovers:
{json.dumps(voiceovers, indent=2)}
"""

        response = self.safe_invoke([
            SystemMessage(content="Return ONLY valid JSON array of strings."),
            HumanMessage(content=prompt)
        ])

        raw = response.content.strip()

        try:
            enhanced = json.loads(raw)
            return enhanced
        except:
            raise RuntimeError("❌ JSON parsing failed. RAW: " + raw)


