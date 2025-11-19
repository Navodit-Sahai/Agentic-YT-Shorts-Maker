"""
AI Video Generator - Streamlit Frontend
Workflow: Idea → Enhancement → Research → Script → Voiceover Enhancement → Images → Audio → Video
"""

import streamlit as st
import os
import json
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

from src.tools.enhancer import IdeaEnhancer
from src.tools.researcher import VideoResearcher
from src.tools.script_writer import ScriptWriter
from src.tools.voiceover_enhancer import VoiceoverEnhancer
from src.tools.image_generator import ImageGenerator
from src.tools.audio_generator import AudioGenerator
from src.tools.video_assembler import VideoAssembler
from src.tools.emailer import VideoEmailer

load_dotenv()

# ------------------------ Page Configuration ------------------------
st.set_page_config(page_title="AI Video Generator", page_icon="🎬", layout="wide")

st.markdown("""
<style>
.main-header {text-align:center;padding:2rem 0;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);color:white;border-radius:10px;margin-bottom:2rem;}
.step-container {background:#f8f9fa;padding:1.5rem;border-radius:10px;margin:1rem 0;border-left:4px solid #667eea;}
.success-box {background:#d4edda;padding:1rem;border-radius:5px;border-left:4px solid #28a745;}
.info-box {background:#d1ecf1;padding:1rem;border-radius:5px;border-left:4px solid #17a2b8;}
.voiceover-comparison {background:#fff3cd;padding:1rem;border-radius:5px;border-left:4px solid #ffc107;margin:0.5rem 0;}
</style>
""", unsafe_allow_html=True)

# ------------------------ Session State Initialization ------------------------
def init_session():
    keys = ['enhanced_idea', 'research_data', 'script', 
            'original_voiceovers', 'enhanced_voiceovers', 
            'image_paths', 'audio_paths', 'video_path']
    for k in keys:
        if k not in st.session_state:
            st.session_state[k] = [] if 'paths' in k or 'voiceovers' in k else None

# ------------------------ API Key Check ------------------------
def check_api_keys():
    required_keys = {
        "GROQ_API_KEY": "Groq (LLM)",
        "TAVILY_API_KEY": "Tavily (Research)",
        "REPLICATE_API_TOKEN": "Replicate (Images)",
        "ELEVENLABS_API_KEY": "ElevenLabs (Audio)"
    }
    missing = [f"{v}: `{k}`" for k, v in required_keys.items() if not os.getenv(k)]
    if missing:
        st.markdown("Please set the following environment variables:")
        for m in missing: st.code(m)
        st.info("💡 Use `.env` file or Streamlit secrets")
        return False
    return True

# ------------------------ Main App ------------------------
def main():
    init_session()
    
    # Header
    st.markdown('<div class="main-header"><h1>🎬 AI Video Generator</h1><p>Transform ideas into professional videos with AI</p></div>', unsafe_allow_html=True)
    
    if not check_api_keys(): st.stop()

    # ------------------------ Sidebar ------------------------
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Video Settings
        st.subheader("📹 Video Settings")
        duration = st.slider("Duration (seconds)", 30, 120, 60, 15)
        num_scenes = st.selectbox("Number of Scenes", [3,4,5,6], index=1)
        
        # Image Settings
        st.subheader("🖼️ Image Settings")
        aspect_ratio_options = {
            "16:9 (Landscape)": "16:9",
            "9:16 (Portrait/Vertical)": "9:16",
            "1:1 (Square)": "1:1",
            "4:3 (Standard)": "4:3",
            "3:4 (Portrait)": "3:4",
            "21:9 (Ultrawide)": "21:9"
        }
        selected_ratio = st.selectbox(
            "Aspect Ratio",
            options=list(aspect_ratio_options.keys()),
            index=0,
            help="Choose the aspect ratio for generated images"
        )
        aspect_ratio = aspect_ratio_options[selected_ratio]
        
        # Audio Settings
        st.subheader("🎤 Audio Settings")
        use_voiceover_enhancer = st.checkbox("✨ Enhance Voiceovers", value=True)
        voice_name = st.selectbox("Voice", ["rachel","drew","clyde","paul","emily","josh"])
        
        # Video Assembly Settings
        st.subheader("🎞️ Video Assembly")
        transition_type = st.selectbox("Transition Effect", ["fade","crossfade","none"], index=0)
        transition_duration = st.slider("Transition Duration (seconds)", 0.0,2.0,0.5,0.1)
        
        # Background Music
        st.subheader("🎵 Background Music")
        background_music_path = st.text_input("Music Path (optional)", placeholder=r"C:\path\to\music.mp3")
        background_volume = st.slider("Music Volume", 0.0,0.5,0.1,0.05) if background_music_path else 0.1
        
        # Output
        output_dir = st.text_input("Output Directory", "output")

        if st.button("🗑️ Clear All Progress", use_container_width=True):
            for k in ['enhanced_idea','research_data','script','original_voiceovers','enhanced_voiceovers','image_paths','audio_paths','video_path']:
                st.session_state[k] = [] if 'paths' in k or 'voiceovers' in k else None
            st.rerun()

    # ------------------------ Tabs ------------------------
    tab1, tab2, tab3, tab4 = st.tabs(["🎥 Create Video","📊 View Script","🎤 Voiceovers","📧 Share"])
    
    # ------------------------ Tab 1: Create Video ------------------------
    with tab1:
        st.markdown('<div class="step-container">', unsafe_allow_html=True)
        st.subheader("Step 1️⃣: Enter Video Idea")
        video_idea = st.text_area("What's your video about?", height=100)
        
        # Display current settings
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Duration", f"{duration}s")
        with col2:
            st.metric("Scenes", num_scenes)
        with col3:
            st.metric("Aspect Ratio", aspect_ratio)
        
        generate_btn = st.button("🚀 Generate Video", type="primary")
        st.markdown('</div>', unsafe_allow_html=True)

        if generate_btn and video_idea:
            try:
                project_dir = Path(output_dir)/datetime.now().strftime("%Y%m%d_%H%M%S")
                project_dir.mkdir(parents=True, exist_ok=True)

                # Step 2: Enhance Idea
                st.subheader("Step 2️⃣: Enhancing Idea")
                enhanced = IdeaEnhancer().enhance(video_idea)
                st.session_state.enhanced_idea = enhanced
                st.success(f"✅ Enhanced Idea: {enhanced}")

                # Step 3: Research
                st.subheader("Step 3️⃣: Research")
                research = VideoResearcher().research(enhanced)
                st.session_state.research_data = research
                with st.expander("📚 View Research Summary"): st.write(research)

                # Step 4: Generate Script
                st.subheader("Step 4️⃣: Writing Script")
                writer = ScriptWriter()
                script = writer.generate_script(topic=enhanced, duration=duration, research_data=research, num_scenes=num_scenes)
                st.session_state.script = script
                original_voiceovers = writer.get_voiceovers(script)
                st.session_state.original_voiceovers = original_voiceovers
                with open(project_dir/"script.json",'w') as f: json.dump(script,f,indent=2)
                st.success(f"✅ Script with {len(script['scenes'])} scenes created")

                # Step 5: Enhance Voiceovers
                voiceovers_to_use = original_voiceovers
                if use_voiceover_enhancer:
                    st.subheader("Step 5️⃣: Enhancing Voiceovers")
                    enhanced_voiceovers = VoiceoverEnhancer().enhance_voiceovers(voiceovers=original_voiceovers,duration=duration,topic=video_idea)
                    st.session_state.enhanced_voiceovers = enhanced_voiceovers
                    voiceovers_to_use = enhanced_voiceovers
                    st.success("✅ Voiceovers enhanced")
                else:
                    st.info("Voiceover enhancement skipped")

                # Step 6: Generate Images
                st.subheader("Step 6️⃣: Generating Images")
                st.info(f"📐 Using aspect ratio: {aspect_ratio}")
                image_paths = []
                image_gen = ImageGenerator()
                for i, scene in enumerate(script['scenes']):
                    img_path = project_dir/f"image_{i+1:03d}.png"
                    image_paths.append(
                        image_gen.generate_image(
                            prompt=scene['visual'],
                            output_path=str(img_path),
                            aspect_ratio=aspect_ratio  # Use user-selected aspect ratio
                        )
                    )
                st.session_state.image_paths = image_paths
                st.success(f"✅ {len(image_paths)} images generated with {aspect_ratio} aspect ratio")

                # Step 7: Generate Audio
                st.subheader("Step 7️⃣: Generating Audio")
                audio_paths = []
                audio_gen = AudioGenerator()
                for i, vo_text in enumerate(voiceovers_to_use,1):
                    audio_paths.append(audio_gen.generate_audio(vo_text, str(project_dir/f"audio_{i:03d}.mp3"), voice_name))
                st.session_state.audio_paths = audio_paths
                st.success(f"✅ {len(audio_paths)} audio files generated")

                # Step 8: Assemble Video
                st.subheader("Step 8️⃣: Assembling Video")
                assembler = VideoAssembler()
                text_overlays = [s['text_overlay'] for s in script['scenes']]
                bg_music = background_music_path if background_music_path and os.path.exists(background_music_path) else None
                final_video_path = project_dir/"final_video.mp4"
                video_path = assembler.assemble_video(
                    image_paths=image_paths,
                    audio_paths=audio_paths,
                    text_overlays=text_overlays,
                    background_music_path=bg_music,
                    background_volume=background_volume,
                    output_path=str(final_video_path),
                    fps=24,
                    transition_type=transition_type,
                    transition_duration=transition_duration
                )
                st.session_state.video_path = video_path
                st.success("🎉 Video created successfully!")
                st.video(video_path)
                with open(video_path,'rb') as f:
                    st.download_button("⬇️ Download Video", data=f, file_name=f"ai_video_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4", mime="video/mp4")
            
            except Exception as e:
                st.error(f"❌ Error: {e}")
    
    # ------------------------ Tab 2: Script ------------------------
    with tab2:
        st.subheader("📄 Generated Script")
        script = st.session_state.script
        if script:
            st.markdown(f"**Title:** {script['title']} | **Duration:** {script['total_duration']}s | Scenes: {len(script['scenes'])}")
            for scene in script['scenes']:
                with st.expander(f"Scene {scene['scene_number']} ({scene['duration']}s)"):
                    st.info(scene['visual'])
                    st.success(scene['voiceover'])
                    st.warning(scene['text_overlay'])
        else:
            st.info("Generate a video first to view the script")

    # ------------------------ Tab 3: Voiceovers ------------------------
    with tab3:
        st.subheader("🎤 Voiceover Comparison")
        orig = st.session_state.original_voiceovers
        enh = st.session_state.enhanced_voiceovers
        if orig and enh:
            for i,(o,e) in enumerate(zip(orig,enh),1):
                st.markdown(f"### Scene {i}")
                c1,c2 = st.columns(2)
                with c1: st.info(o); st.caption(f"Words: {len(o.split())}")
                with c2: st.success(e); st.caption(f"Words: {len(e.split())}")
        elif orig:
            for i,o in enumerate(orig,1): st.write(f"Scene {i}: {o}")
        else:
            st.info("Generate a video first to see voiceovers")

    # ------------------------ Tab 4: Share ------------------------
    with tab4:
        st.subheader("📧 Share Video")
        if st.session_state.video_path and os.path.exists(st.session_state.video_path):
            with st.form("email_form"):
                email = st.text_input("Recipient Email", placeholder="user@example.com")
                if st.form_submit_button("📨 Send via Email"):
                    if email:
                        st.success(f"✅ Video would be sent to {email} (requires hosting for actual sending)")
                    else:
                        st.warning("Enter a valid email")
        else:
            st.info("Generate a video first to share")

    st.markdown('<div style="text-align:center;color:#666;padding:1rem;">Made with ❤️ using AI | Powered by Groq, Tavily, Replicate, ElevenLabs & MoviePy</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()