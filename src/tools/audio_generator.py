"""
Audio Generation using ElevenLabs API
Converts text to high-quality speech using the ElevenLabs REST API.
"""

import os
from pathlib import Path
from typing import Optional, List

import requests


class AudioGenerator:
    """
    ElevenLabs TTS Audio Generator Wrapper
    """

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the generator.

        Args:
            api_key: Optional API key (falls back to ELEVENLABS_API_KEY env variable)
        """
        self.api_key = api_key or os.getenv("ELEVENLABS_API_KEY")
        if not self.api_key:
            raise ValueError(
                "❌ ElevenLabs API key missing. "
                "Set ELEVENLABS_API_KEY environment variable or pass it explicitly."
            )

        self.base_url = "https://api.elevenlabs.io/v1"

        # Predefined voice IDs
        self.voices = {
            "rachel": "21m00Tcm4TlvDq8ikWAM",
            "drew": "29vD33N1CtxCmqQRPOHJ",
            "clyde": "2EiwWnXFnvU5JabPnv8n",
            "paul": "5Q0t7uMcjvnagumLfvZi",
            "domi": "AZnzlk1XvdvUeBnXmlld",
            "emily": "LcfcDJNUP1GQjkzn1xUU",
            "elli": "MF3mGyEYCl7XYWbV9V6O",
            "callum": "N2lVS1w4EtoT3dr4eOWO",
            "patrick": "ODq5zmih8GrVes37Dizd",
            "harry": "SOYHLrjzK2X1ezoPC6cr",
            "liam": "TX3LPaxmHKxFdv7VOQHJ",
            "dorothy": "ThT5KcBeYPX3keUQqHPh",
            "josh": "TxGEqnHWrfWFTfGW9XjX",
            "arnold": "VR6AewLTigWG4xSOukaG",
            "charlotte": "XB0fDUnXU5powFXDhCwa",
        }

    def generate_audio(
        self,
        text: str,
        output_path: str,
        voice_name: str = "rachel",
        model: str = "eleven_multilingual_v2",
        stability: float = 0.5,
        similarity_boost: float = 0.75
    ) -> str:
        """
        Generate audio from text.

        Args:
            text: Text to convert.
            output_path: Save path for MP3 file.
            voice_name: Voice preset.
            model: ElevenLabs model ID.
            stability: Voice stability control.
            similarity_boost: Voice similarity control.

        Returns:
            str: Path to the saved audio file.
        """
        voice_id = self.voices.get(voice_name.lower())
        if not voice_id:
            raise ValueError(f"❌ Unknown voice '{voice_name}'. Use list_available_voices().")

        url = f"{self.base_url}/text-to-speech/{voice_id}"

        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": self.api_key,
        }

        payload = {
            "text": text,
            "model_id": model,
            "voice_settings": {
                "stability": stability,
                "similarity_boost": similarity_boost,
            }
        }

        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()

            save_path = Path(output_path)
            save_path.parent.mkdir(parents=True, exist_ok=True)

            with open(save_path, "wb") as f:
                f.write(response.content)

            return str(save_path)

        except Exception as e:
            raise RuntimeError(f"❌ Failed to generate audio: {e}")

    def generate_multiple_audios(
        self,
        texts: List[str],
        output_dir: str = "generated_audio",
        voice_name: str = "rachel",
        model: str = "eleven_multilingual_v2"
    ) -> List[str]:
        """
        Generate multiple audio files in batch.

        Args:
            texts: List of text strings.
            output_dir: Directory to store outputs.
            voice_name: Voice preset.
            model: Model ID.

        Returns:
            List of file paths.
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        file_paths = []

        for i, text in enumerate(texts, start=1):
            file_path = output_dir / f"audio_{i:03d}.mp3"

            try:
                result = self.generate_audio(
                    text=text,
                    output_path=str(file_path),
                    voice_name=voice_name,
                    model=model
                )
                file_paths.append(result)
                print(f"✅ Generated audio {i}/{len(texts)}")

            except Exception as e:
                print(f"⚠️ Error generating audio {i}: {e}")

        return file_paths

    def list_available_voices(self) -> dict:
        """Return dict of selectable voices."""
        return self.voices


