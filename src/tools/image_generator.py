"""
STEP 4 :Image Generation using Flux AI (via Replicate API)
"""

import os
import requests
import replicate
from typing import Optional, List
from pathlib import Path


class ImageGenerator:
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Flux AI Image Generator
        
        Args:
            api_key: Replicate API key (or set REPLICATE_API_TOKEN env var)
        """
        self.api_key = api_key or os.getenv("REPLICATE_API_TOKEN")
        
        if not self.api_key:
            raise ValueError("Replicate API key required! Set REPLICATE_API_TOKEN")

        os.environ["REPLICATE_API_TOKEN"] = self.api_key

        self.model ="black-forest-labs/flux-schnell"
        
    
    def generate_image(
        self,
        prompt: str,
        output_path: str,
        aspect_ratio: str = "16:9",
        num_outputs: int = 1,
        output_format: str = "png",
        output_quality: int = 90
    ) -> str:
        """
        Generate a single image from text prompt
        
        Args:
            prompt: Text description of image
            output_path: Where to save the image
            aspect_ratio: Image aspect ratio (16:9, 1:1, 9:16, etc.)
            num_outputs: Number of images to generate
            output_format: Image format (png, jpg, webp)
            output_quality: Quality 1-100
            
        Returns:
            Path to saved image
        """
        try:

            output = replicate.run(
                self.model,
                input={
                    "prompt": prompt,
                    "num_outputs": num_outputs,
                    "aspect_ratio": aspect_ratio,
                    "output_format": output_format,
                    "output_quality": output_quality,
                    "disable_safety_checker": False
                }
            )
            
            image_url = output[0] if isinstance(output, list) else output
            response = requests.get(image_url, timeout=30)
            response.raise_for_status()
            
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'wb') as f:
                f.write(response.content)     
            
            return str(output_path)
            
        except Exception as e:
            print(f"   ❌ Error generating image: {e}")
            raise
    
    def generate_multiple_images(
        self,
        prompts: List[str],
        output_dir: str = "generated_images",
        aspect_ratio: str = "16:9",
        output_format: str = "png"
    ) -> List[str]:
        """
        Generate multiple images from a list of prompts
        
        Args:
            prompts: List of text prompts
            output_dir: Directory to save images
            aspect_ratio: Image aspect ratio
            output_format: Image format
            
        Returns:
            List of paths to saved images
        """
        
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        image_paths = []
        
        for i, prompt in enumerate(prompts, 1):
            output_path = output_dir / f"image_{i:03d}.{output_format}"
            
            try:
                path = self.generate_image(
                    prompt=prompt,
                    output_path=str(output_path),
                    aspect_ratio=aspect_ratio,
                    output_format=output_format
                )
                image_paths.append(path)
                
            except Exception as e:
                print(f"   ⚠️ Skipping image {i}: {e}")
                continue
        
        print("\n" + "=" * 60)
        print(f"✅ Generated {len(image_paths)}/{len(prompts)} images successfully")
        print("=" * 60)
        
        return image_paths
    
    def enhance_prompt(self, simple_prompt: str) -> str:
        """
        Enhance a simple prompt with quality modifiers
        
        Args:
            simple_prompt: Basic prompt text
            
        Returns:
            Enhanced prompt with quality keywords
        """
        enhancements = [
            "professional photography",
            "cinematic lighting",
            "high detail",
            "8k resolution",
            "sharp focus"
        ]
        
        return f"{simple_prompt}, {', '.join(enhancements)}"

# if __name__ == "__main__":
#     from dotenv import load_dotenv
#     load_dotenv()
    
#     # Initialize generator
#     generator = ImageGenerator()
    
#     scene_prompts = [
#         "A modern data center with glowing servers",
#         "An AI neural network visualization with blue connections",
#         "A person using holographic AI interface",
#         "Futuristic city skyline at night with neon lights"
#     ]
    
#     # Enhance all prompts
#     enhanced_prompts = [generator.enhance_prompt(p) for p in scene_prompts]
    
#     image_paths = generator.generate_multiple_images(
#         prompts=enhanced_prompts,
#         output_dir="output/scenes",
#         aspect_ratio="16:9"
#     )
    
#     print(f"\n✅ All images saved in: output/scenes/")
#     for i, path in enumerate(image_paths, 1):
#         print(f"   {i}. {path}")