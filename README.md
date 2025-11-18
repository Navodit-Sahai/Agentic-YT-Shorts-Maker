# 🎬 AI Video Generator

> Transform your ideas into professional, cinematic videos with AI-powered automation

An end-to-end AI video generation pipeline that takes a simple text idea and produces a complete video with voiceovers, images, text overlays, and background music. Built with LangChain, Groq, ElevenLabs, Replicate, and MoviePy.

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Features

- 🤖 **AI-Powered Script Generation** - Groq LLaMA 3.3 generates structured video scripts
- 🔍 **Web Research Integration** - Tavily API enriches content with real-time information
- 🎨 **High-Quality Image Generation** - Flux AI creates cinematic 16:9 images
- 🎙️ **Natural Text-to-Speech** - ElevenLabs generates professional voiceovers
- ✨ **Voiceover Enhancement** - AI improves script flow and emotional impact
- 🎬 **Advanced Video Assembly** - Ken Burns effects, transitions, and text animations
- 🎵 **Background Music Support** - Add custom background tracks with volume control
- 📧 **Email Sharing** - Send completed videos via Resend API
- 🖥️ **Beautiful Web Interface** - Streamlit-based UI with real-time progress tracking

## 🎥 Demo Workflow

```
Your Idea → Enhancement → Research → Script Generation → 
Voiceover Enhancement → Image Generation → Audio Generation → 
Video Assembly → Final Video
```

## 📋 Prerequisites

- Python 3.9 or higher
- FFmpeg (for video processing)
- ImageMagick (for text overlays)

### API Keys Required

You'll need API keys for the following services:

1. **Groq** - LLM for script generation ([Get API Key](https://console.groq.com))
2. **Tavily** - Web research ([Get API Key](https://tavily.com))
3. **Replicate** - Image generation ([Get API Key](https://replicate.com))
4. **ElevenLabs** - Text-to-speech ([Get API Key](https://elevenlabs.io))
5. **Resend** (Optional) - Email delivery ([Get API Key](https://resend.com))

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Navodit-Sahai/Agentic-YT-Shorts-Maker
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

**Windows:**
```bash
# Using Chocolatey
choco install ffmpeg

# Or download from https://ffmpeg.org/download.html
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt update
sudo apt install ffmpeg
```

### 5. Install ImageMagick

**Windows:**
- Download from [ImageMagick Downloads](https://imagemagick.org/script/download.php)
- Update the path in `video_assembler.py`:
  ```python
  change_settings({"IMAGEMAGICK_BINARY": r"C:\Path\To\Your\magick.exe"})
  ```

**macOS:**
```bash
brew install imagemagick
```

**Linux:**
```bash
sudo apt install imagemagick
```

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```env
# Required API Keys
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
REPLICATE_API_TOKEN=your_replicate_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here

# Optional
RESEND_API_KEY=your_resend_api_key_here
```

## 🎮 Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Basic Workflow

1. **Enter Your Video Idea**
   ```
   Example: "The future of renewable energy and its impact on climate change"
   ```

2. **Configure Settings** (Sidebar)
   - Duration: 30-120 seconds
   - Number of scenes: 3-6
   - Voice selection: Choose from 15+ voices
   - Transition effects: Fade, crossfade, or none
   - Background music: (Optional) Add custom audio

3. **Generate Video**
   - Click "🚀 Generate Video"
   - Watch the progress through 8 automated steps
   - Preview and download your final video

### Advanced Features

#### Voiceover Enhancement
Toggle "✨ Enhance Voiceovers" to improve script flow and emotional impact:
- Makes narration more cinematic
- Ensures smooth scene transitions
- Maintains proper timing (2-3 words per second)

#### Background Music
Add custom background music:
1. Provide the full path to your audio file
2. Adjust volume (0.0 - 0.5)
3. Music will automatically loop to match video duration

#### Ken Burns Effect
Adds subtle zoom and pan animations to images for a more dynamic feel (enabled by default)

#### Word-by-Word Text Animation
Text overlays appear word-by-word for better readability (enabled by default)

## 📁 Project Structure

```
ai-video-generator/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables (create this)
├── README.md                      # This file
├── src/
│   └── tools/
│       ├── __init__.py
│       ├── enhancer.py            # Idea enhancement with LLM
│       ├── researcher.py          # Web research with Tavily
│       ├── script_writer.py       # Script generation with Groq
│       ├── voiceover_enhancer.py  # Voiceover improvement
│       ├── image_generator.py     # Image generation with Flux AI
│       ├── audio_generator.py     # TTS with ElevenLabs
│       ├── video_assembler.py     # Video assembly with MoviePy
│       └── emailer.py             # Email sharing with Resend
└── output/                        # Generated videos (auto-created)
    └── YYYYMMDD_HHMMSS/          # Timestamped project folders
        ├── script.json
        ├── image_001.png
        ├── audio_001.mp3
        └── final_video.mp4
```

## 🔧 Configuration Options

### Video Settings

| Setting | Options | Default | Description |
|---------|---------|---------|-------------|
| Duration | 30-120s | 60s | Total video length |
| Scenes | 3-6 | 4 | Number of scenes |
| Voice | 15+ options | Rachel | TTS voice selection |
| Transition | fade/crossfade/none | fade | Scene transitions |
| Transition Duration | 0-2s | 0.5s | Transition length |

### Voice Options

Available voices: `rachel`, `drew`, `clyde`, `paul`, `emily`, `josh`, `domi`, `elli`, `callum`, `patrick`, `harry`, `liam`, `dorothy`, `arnold`, `charlotte`

## 🎯 Use Cases

- 🎓 **Educational Content** - Create explainer videos for complex topics
- 📱 **Social Media** - Generate engaging short-form content
- 🎨 **Marketing** - Produce product demos and promotional videos
- 📰 **News Summaries** - Visualize current events and trending topics
- 🔬 **Research Presentations** - Transform papers into video format
- 🎪 **Entertainment** - Create story-based content

## 🐛 Troubleshooting

### Common Issues

**1. "Module object is not callable" error**
- Ensure you have the correct MoviePy version (1.0.3)
- Check ImageMagick binary path in `video_assembler.py`

**2. Images not generating**
- Verify Replicate API key is correct
- Check internet connection
- Ensure sufficient API credits

**3. Audio generation fails**
- Verify ElevenLabs API key
- Check if text is within character limits
- Ensure voice name is valid

**4. Video assembly crashes**
- Install FFmpeg properly
- Check ImageMagick installation
- Verify all input files exist

**5. "GROQ_API_KEY not set" error**
- Create `.env` file in project root
- Add all required API keys
- Restart the application

## 📊 Cost Estimation

Approximate costs per video (60 seconds, 4 scenes):

| Service | Usage | Cost |
|---------|-------|------|
| Groq (LLM) | ~5-10K tokens | Free tier |
| Tavily (Research) | 1 search query | Free tier |
| Replicate (Images) | 4 images | ~$0.12 |
| ElevenLabs (Audio) | ~120-200 chars | ~$0.02 |
| **Total per video** | | **~$0.14** |

*Costs vary based on settings and API pricing. Most services offer free tiers for testing.*

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Format code
black src/ app.py

# Lint code
flake8 src/ app.py
```

## 📝 Roadmap

- [ ] Add more image generation models (DALL-E, Midjourney)
- [ ] Support for longer videos (5+ minutes)
- [ ] Multi-language support
- [ ] Subtitle generation
- [ ] Advanced video effects library
- [ ] Batch video generation
- [ ] Video templates and themes
- [ ] Direct YouTube/TikTok upload
- [ ] Cloud deployment (AWS, GCP, Azure)
- [ ] API endpoint for programmatic access

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Groq](https://groq.com) - Ultra-fast LLM inference
- [Tavily](https://tavily.com) - AI-powered web research
- [Replicate](https://replicate.com) - Easy ML model deployment
- [ElevenLabs](https://elevenlabs.io) - Realistic text-to-speech
- [MoviePy](https://zulko.github.io/moviepy/) - Video editing library
- [Streamlit](https://streamlit.io) - Beautiful web apps for ML

## 📞 Support

- 📧 Email: sahainavodit781@gmail.com
- 🐛 Issues: [GitHub Issues](https://github.com/Navodit-Sahai/Agentic-YT-Shorts-Maker/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/Navodit-Sahai/Agentic-YT-Shorts-Maker/discussions)

---

<div align="center">

Made with ❤️ by Navodit Sahai

If this project helped you, consider buying me a coffee! ☕

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-Support-yellow?style=for-the-badge&logo=buy-me-a-coffee)](https://buymeacoffee.com/yourname)

</div>
