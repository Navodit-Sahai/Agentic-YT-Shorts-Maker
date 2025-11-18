"""
STEP 6: Video Assembler using MoviePy
Combines images + audio + text overlays + optional background music into a final video.
Includes Ken Burns effect (zoom + pan on images) and word-by-word text animation.
"""

from moviepy.config import change_settings
change_settings({"IMAGEMAGICK_BINARY": r"C:\Downloads\ImageMagick-7.1.2-Q16-HDRI\magick.exe"})

from typing import List, Optional, Tuple
from pathlib import Path
from moviepy.editor import (
    ImageClip,
    AudioFileClip,
    TextClip,
    CompositeVideoClip,
    CompositeAudioClip,
    concatenate_videoclips,
    concatenate_audioclips
)
from moviepy.video.fx.all import fadein, fadeout

class VideoAssembler:
    def __init__(self):
        print("VideoAssembler initialized.")

    def create_scene_clip(
        self,
        image_path: str,
        audio_path: str,
        text_overlay: Optional[str] = None,
        text_position: str = "bottom",
        font_size: int = 60,
        font_color: str = "white",
        transition_type: str = "fade",
        transition_duration: float = 0.5,
        ken_burn: bool = True,
        word_by_word: bool = True
    ) -> CompositeVideoClip:
        """Create a single scene clip with image, audio, Ken Burns effect, and optional animated text"""
        
        audio_clip = AudioFileClip(audio_path)
        duration = audio_clip.duration

        image_clip = ImageClip(image_path).set_duration(duration).set_audio(audio_clip)

        # ---------- Ken Burns Effect ----------
        if ken_burn:
            start_zoom = 1.0
            end_zoom = 1.2
            def zoom_func(get_frame, t):
                frame = get_frame(t)
                return ImageClip(frame).resize(start_zoom + (end_zoom - start_zoom) * (t / duration)).get_frame(0)
            image_clip = image_clip.fl(zoom_func, apply_to=['mask'])

        # ---------- Transitions ----------
        if transition_type == "fade" and transition_duration > 0:
            image_clip = fadein(image_clip, transition_duration)
            image_clip = fadeout(image_clip, transition_duration)

        # ---------- Word-by-word Text Overlay ----------
        text_clips = []
        if text_overlay and word_by_word:
            words = text_overlay.split()
            num_words = len(words)
            word_duration = duration*0.45 / max(num_words, 1)
            for i, word in enumerate(words):
                txt_clip = TextClip(
                    word,
                    fontsize=font_size,
                    color=font_color,
                    font="Arial-Bold",
                    stroke_color="black",
                    stroke_width=2,
                    method="caption"
                ).set_position({"top": ("center", 0.1), "center": "center"}.get(text_position, ("center", 0.85)), relative=True
                ).set_start(i * word_duration).set_duration(word_duration)
                text_clips.append(txt_clip)
            return CompositeVideoClip([image_clip, *text_clips])
        
        # Fallback: whole text at once
        if text_overlay:
            pos = {"top": ("center", 0.1), "center": "center"}.get(text_position, ("center", 0.85))
            txt_clip = TextClip(
                text_overlay,
                fontsize=font_size,
                color=font_color,
                font="Arial-Bold",
                stroke_color="black",
                stroke_width=3,
                method="caption",
                size=(image_clip.w * 0.8, None)
            ).set_position(pos, relative=True).set_duration(duration)
            return CompositeVideoClip([image_clip, txt_clip])

        return CompositeVideoClip([image_clip])

    def assemble_video(
        self,
        image_paths: List[str],
        audio_paths: List[str],
        text_overlays: Optional[List[str]] = None,
        background_music_path: Optional[str] = None,
        background_volume: float = 0.1,
        output_path: str = "output_video.mp4",
        fps: int = 24,
        resolution: Optional[Tuple[int, int]] = None,
        transition_type: str = "fade",
        transition_duration: float = 0.5,
        ken_burn: bool = True,
        word_by_word: bool = True
    ) -> str:
        """Assemble video from images, audio, and optional background music"""
        
        if len(image_paths) != len(audio_paths):
            raise ValueError("Image and audio counts do not match.")

        text_overlays = text_overlays or [""] * len(image_paths)
        if len(text_overlays) != len(image_paths):
            raise ValueError("Text overlay count does not match images.")

        clips = []
        try:
            for img, audio, text in zip(image_paths, audio_paths, text_overlays):
                clip = self.create_scene_clip(
                    img, audio, text,
                    transition_type=transition_type,
                    transition_duration=transition_duration,
                    ken_burn=ken_burn,
                    word_by_word=word_by_word
                )
                if resolution:
                    clip = clip.resize(resolution)
                clips.append(clip)

            final_video = concatenate_videoclips(clips, method="compose")

            if background_music_path and Path(background_music_path).exists():
                try:
                    bg_music = AudioFileClip(background_music_path)
                    video_duration = final_video.duration
                    if bg_music.duration < video_duration:
                        loops = int(video_duration / bg_music.duration) + 1
                        bg_music = concatenate_audioclips([bg_music] * loops).subclip(0, video_duration)
                    else:
                        bg_music = bg_music.subclip(0, video_duration)
                    bg_music = bg_music.volumex(background_volume)
                    final_video = final_video.set_audio(CompositeAudioClip([final_video.audio, bg_music]))
                except Exception as e:
                    print(f"⚠️ Could not add background music: {e}")

            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            final_video.write_videofile(
                str(output_path),
                fps=fps,
                codec="libx264",
                audio_codec="aac",
                threads=4,
                preset="medium"
            )

            return str(output_path)
        
        finally:
            for clip in clips:
                try:
                    clip.close()
                except:
                    pass

    def create_video_from_scenes(
        self,
        scenes: List[dict],
        background_music_path: Optional[str] = None,
        background_volume: float = 0.1,
        output_path: str = "output_video.mp4",
        fps: int = 24,
        transition_type: str = "fade",
        transition_duration: float = 0.5,
        ken_burn: bool = True,
        word_by_word: bool = True
    ) -> str:
        return self.assemble_video(
            image_paths=[s["image"] for s in scenes],
            audio_paths=[s["audio"] for s in scenes],
            text_overlays=[s.get("text", "") for s in scenes],
            background_music_path=background_music_path,
            background_volume=background_volume,
            output_path=output_path,
            fps=fps,
            transition_type=transition_type,
            transition_duration=transition_duration,
            ken_burn=ken_burn,
            word_by_word=word_by_word
        )

# # ------------------------ Test Block ------------------------
# if __name__ == "__main__":
#     assembler = VideoAssembler()
    
#     test_audios = [
#         r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\yt-shorts-automater\output\20251118_233916\audio_001.mp3",
#         r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\yt-shorts-automater\output\20251118_233916\audio_002.mp3",
#         r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\yt-shorts-automater\output\20251118_233916\audio_003.mp3",
#         r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\yt-shorts-automater\output\20251118_233916\audio_004.mp3"
#     ]
#     test_images = [
#         r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\yt-shorts-automater\output\20251118_234221\image_001.png",
#         r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\yt-shorts-automater\output\20251118_234221\image_002.png",
#         r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\yt-shorts-automater\output\20251118_234221\image_003.png",
#         r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\yt-shorts-automater\output\20251118_234221\image_004.png"
#     ]
#     test_texts = [
#         "Discover India's hidden gems",
#         "Explore unique cultural experiences",
#         "Immerse in local traditions and history",
#         "Unconventional destinations await"
#     ]
    
#     output_video = assembler.assemble_video(
#         image_paths=test_images,
#         audio_paths=test_audios,
#         text_overlays=test_texts,
#         background_volume=0.1,
#         output_path="AI_video.mp4",
#         fps=24,
#         transition_type="fade",
#         transition_duration=0.5,
#         ken_burn=True,
#         word_by_word=True
#     )
#     print(f"✅ Video created: {output_video}")
