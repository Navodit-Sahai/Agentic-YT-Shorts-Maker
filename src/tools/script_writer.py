"""
STEP 3: AI Video Script Generator using LangChain + Groq
"""

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field
from typing import List, Dict, Optional
import os, json, re
from dotenv import load_dotenv
load_dotenv()

class Scene(BaseModel):
    scene_number: int
    duration: int
    visual: str
    voiceover: str
    text_overlay: str


class VideoScript(BaseModel):
    title: str
    total_duration: int
    scenes: List[Scene]


class ScriptWriter:
    def __init__(self, groq_api_key: Optional[str] = None):
        self.api_key = groq_api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("❌ Missing GROQ_API_KEY environment variable.")

        self.llm = ChatGroq(
            groq_api_key=self.api_key,
            model_name="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=3500
        )

        self.parser = PydanticOutputParser(pydantic_object=VideoScript)

        self.prompt = PromptTemplate(
            template="""
You are a cinematic short-form video script writer.

RULES:
- VISUAL: 20–40 word detailed cinematic AI-image prompt.
- VOICEOVER: MUST be between {min_words}-{max_words} words.
- TEXT OVERLAY: 10-15 word text about the topic (similar to caption).
- Output ONLY valid JSON. No markdown. No explanations.

{format_instructions}

Create a {duration}-second cinematic video about "{topic}".

Specs:
- Total scenes: {num_scenes}
- Seconds per scene: {seconds_per_scene}
- Required voiceover length: {min_words}-{max_words} words

Research summary:
{research_summary}

Return ONLY valid JSON.
""",
            input_variables=[
                "topic", "duration", "num_scenes", "seconds_per_scene",
                "research_summary", "min_words", "max_words",
                "format_instructions"
            ],
        )

    def generate_script(
        self,
        topic: str,
        duration: int = 60,
        research_data: Optional[Dict] = None,
        num_scenes: Optional[int] = None
    ) -> Dict:

        num_scenes = num_scenes or self._auto_scene_count(duration)
        seconds_per_scene = duration // num_scenes
        ideal_words = seconds_per_scene * 2
        min_words = max(12, ideal_words - 6)
        max_words = ideal_words + 6

        research_summary = self._format_research(research_data)

        prompt_text = self.prompt.format(
            topic=topic,
            duration=duration,
            num_scenes=num_scenes,
            seconds_per_scene=seconds_per_scene,
            research_summary=research_summary,
            min_words=min_words,
            max_words=max_words,
            format_instructions=self.parser.get_format_instructions()
        )

        try:

            response = self.llm.invoke([
                SystemMessage(content="You MUST output only valid JSON."),
                HumanMessage(content=prompt_text)
            ])

            raw = response.content
            print("\n================ RAW LLM RESPONSE ================")
            print(raw)
            print("=================================================\n")


            json_str = self._extract_json(raw)


            parsed_script = self.parser.parse(json_str)

        except Exception as e:
            raise RuntimeError(f"❌ Groq Parsing Error: {e}")

        return self._validate_script(parsed_script, duration, num_scenes, seconds_per_scene)


    def _extract_json(self, text: str) -> str:
        """Extract ONLY the JSON object from messy LLM output."""
        text = re.sub(r"```json|```", "", text).strip()
        start = text.find("{")
        end = text.rfind("}")
        return text[start:end + 1]

    def _format_research(self, data: Optional[Dict]) -> str:
        if not data:
            return "No research."
        out = []
        if data.get("answer"):
            out.append("Overview: " + data["answer"])
        if data.get("key_points"):
            for i, p in enumerate(data["key_points"][:5], 1):
                out.append(f"{i}. {p}")
        return "\n".join(out)

    def _auto_scene_count(self, duration: int) -> int:
        if duration <= 30: return 3
        if duration <= 45: return 4
        if duration <= 60: return 5
        if duration <= 90: return 6
        return min(10, duration // 12)

    def _validate_script(self, script: VideoScript, duration: int, expected: int, duration_each: int) -> Dict:
        """Fix missing fields & enforce structure."""
        result = script.model_dump()
        scenes = result["scenes"][:expected]

        for i, s in enumerate(scenes):
            s["scene_number"] = i + 1
            s["duration"] = duration_each
            s.setdefault("visual", f"Scene {i+1} visual")
            s.setdefault("voiceover", f"Scene {i+1} voiceover")
            s.setdefault("text_overlay", f"Scene {i+1}")

        result["scenes"] = scenes
        result["total_duration"] = duration
        result.setdefault("title", "Generated Video Script")

        return result

    def save_script(self, script: Dict, output_path="script.json"):
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(script, f, indent=2, ensure_ascii=False)
        print(f"💾 Saved: {output_path}")

    
    def get_voiceovers(self, script: Dict) -> List[str]:
        """
        Extracts all voiceovers from the generated script in order.

        Returns:
            List[str] - Ordered voiceover lines from all scenes.
        """
        scenes = script.get("scenes", [])
        return [scene.get("voiceover", "").strip() for scene in scenes if scene.get("voiceover")]


