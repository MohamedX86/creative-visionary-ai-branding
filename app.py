import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="NeonCore AI Brand Gallery",
    page_icon="🎨",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"

assets = {
    "Logo Concept": ASSETS_DIR / "logo-concept.png",
    "Website Hero Banner": ASSETS_DIR / "hero-banner.png",
    "AI Mascot Character": ASSETS_DIR / "ai-mascot.png",
    "Futuristic Icon Set": ASSETS_DIR / "icon-set.png",
    "Social Media Banner": ASSETS_DIR / "social-banner.png",
}

st.markdown("""
<style>
.stApp {
    background:
    radial-gradient(circle at top left, rgba(0, 255, 255, 0.12), transparent 35%),
    radial-gradient(circle at top right, rgba(140, 0, 255, 0.16), transparent 35%),
    linear-gradient(135deg, #03040a, #07071a, #02030a);
    color: white;
}

[data-testid="stSidebar"] {
    background: rgba(0,0,0,.92);
    border-right: 1px solid rgba(0,255,255,.35);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.hero {
    padding: 55px 35px;
    border-radius: 30px;
    background: rgba(0,0,0,.65);
    border: 1px solid rgba(0,255,255,.35);
    box-shadow: 0 0 45px rgba(0,255,255,.18);
    text-align: center;
    margin-bottom: 35px;
}

.hero h1 {
    font-size: 64px;
    color: #00f5ff;
    text-shadow: 0 0 25px rgba(0,245,255,.75);
}

.hero p {
    font-size: 22px;
    color: #e6e6ff;
}

.section-title {
    font-size: 36px;
    color: #b56cff;
    text-shadow: 0 0 18px rgba(181,108,255,.55);
    margin-top: 35px;
    margin-bottom: 20px;
}

.asset-card {
    background: rgba(0,0,0,.70);
    border: 1px solid rgba(181,108,255,.35);
    border-radius: 24px;
    padding: 18px;
    box-shadow: 0 0 30px rgba(0,0,0,.65);
    margin-bottom: 25px;
}

.asset-card h3 {
    color: #00f5ff;
}

.asset-card p {
    color: #ffffff;
    font-size: 16px;
}

.metric-card {
    background: rgba(0,0,0,.65);
    border: 1px solid rgba(0,255,255,.28);
    border-radius: 20px;
    padding: 22px;
    text-align: center;
    box-shadow: 0 0 25px rgba(0,255,255,.12);
}

.metric-card h2 {
    color: #00f5ff;
    font-size: 38px;
}

.metric-card p {
    color: white;
}

.prompt-box {
    background: rgba(0,0,0,.78);
    border-left: 4px solid #00f5ff;
    padding: 18px;
    border-radius: 16px;
    color: #ffffff;
    margin-bottom: 18px;
}

#MainMenu, footer, header {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ⚡ NeonCore AI")
    st.markdown("**Cyberpunk-Corporate Brand System**")
    st.markdown("---")
    st.markdown("### 📌 Sections")
    st.markdown("""
- Brand Overview  
- Visual Gallery  
- Prompt Library  
- Brand Guidelines  
- Final Case Study  
""")
    st.markdown("---")
    st.markdown("### 🎨 Style")
    st.markdown("""
**Neon Blue**  
**Electric Purple**  
**Dark Corporate**  
**Futuristic AI**
""")

st.markdown("""
<div class="hero">
    <h1>⚡ NeonCore AI</h1>
    <p>Cyberpunk-Corporate Visual Identity powered by AI Image Generation</p>
</div>
""", unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.markdown('<div class="metric-card"><h2>5</h2><p>Generated Assets</p></div>', unsafe_allow_html=True)

with m2:
    st.markdown('<div class="metric-card"><h2>AI</h2><p>Image Generation</p></div>', unsafe_allow_html=True)

with m3:
    st.markdown('<div class="metric-card"><h2>16:9</h2><p>Banner Ratio</p></div>', unsafe_allow_html=True)

with m4:
    st.markdown('<div class="metric-card"><h2>1:1</h2><p>Logo/Icon Ratio</p></div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">🚀 Brand Overview</div>', unsafe_allow_html=True)

st.write("""
NeonCore AI is a fictional futuristic technology startup created as part of a Generative AI visual branding project.

The goal was to build a complete and consistent **Cyberpunk-Corporate** visual identity using AI image generation tools and advanced prompt engineering techniques.
""")

st.markdown('<div class="section-title">🖼️ Visual Asset Gallery</div>', unsafe_allow_html=True)

descriptions = {
    "Logo Concept": "A futuristic logo concept representing NeonCore AI with neon blue and purple cyberpunk branding.",
    "Website Hero Banner": "A cinematic hero banner designed for a futuristic AI startup website.",
    "AI Mascot Character": "A professional AI ambassador character designed to represent the brand across digital platforms.",
    "Futuristic Icon Set": "A consistent technology icon set for AI, security, data, cloud, and digital systems.",
    "Social Media Banner": "A marketing banner designed for social media campaigns and technology advertising.",
}

items = list(assets.items())

for i in range(0, len(items), 2):
    cols = st.columns(2)
    for col, (title, path) in zip(cols, items[i:i+2]):
        with col:
            st.markdown('<div class="asset-card">', unsafe_allow_html=True)
            st.markdown(f"### {title}")
            if path.exists():
                st.image(str(path), use_container_width=True)
            else:
                st.warning(f"Missing file: {path.name}")
            st.write(descriptions[title])
            st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">🧠 Prompt Engineering Library</div>', unsafe_allow_html=True)

prompts = {
    "Logo Concept": "Futuristic AI company logo for NeonCore AI, cyberpunk corporate branding, neon blue and purple glow, minimal luxury tech logo, futuristic geometric symbol, cinematic lighting, black background, ultra detailed, modern corporate identity, glowing edges, premium technology aesthetic, 3D logo render, high contrast.",
    "Website Hero Banner": "Cyberpunk corporate AI headquarters, futuristic office skyline, neon blue and purple lighting, luxury technology company atmosphere, holographic interfaces, cinematic composition, futuristic city, premium branding, ultra realistic, volumetric lighting, highly detailed, science fiction corporate environment, glowing reflections, 8K.",
    "AI Mascot Character": "Futuristic female AI assistant for NeonCore AI, cyberpunk corporate fashion, elegant black techwear suit, glowing blue and purple neon accents, realistic face, cinematic portrait, holographic interface, ultra detailed skin, luxury futuristic aesthetic, highly realistic, professional AI company ambassador, sci-fi atmosphere.",
    "Icon Set": "Cyberpunk corporate technology icon set, futuristic AI icons, holographic style, neon blue and purple color palette, minimal premium UI icons, glowing technology symbols, modern futuristic branding, ultra clean design, dark background, highly detailed, luxury tech aesthetic.",
    "Social Media Banner": "Luxury cyberpunk AI company social media banner for NeonCore AI, futuristic technology branding, neon corporate office, holographic screens, cinematic cyberpunk atmosphere, glowing blue and purple lights, futuristic AI assistant character, premium modern tech advertisement, ultra realistic, detailed composition."
}

for title, prompt in prompts.items():
    st.markdown(f"""
    <div class="prompt-box">
        <h3>{title}</h3>
        <p>{prompt}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-title">🎨 Brand Guidelines</div>', unsafe_allow_html=True)

g1, g2, g3 = st.columns(3)

with g1:
    st.markdown("""
    <div class="asset-card">
    <h3>Color Palette</h3>
    <p>Neon Blue, Electric Purple, Cyber Cyan, Black, White Glow.</p>
    </div>
    """, unsafe_allow_html=True)

with g2:
    st.markdown("""
    <div class="asset-card">
    <h3>Visual Style</h3>
    <p>Cyberpunk-Corporate, cinematic, futuristic, premium, and technology-driven.</p>
    </div>
    """, unsafe_allow_html=True)

with g3:
    st.markdown("""
    <div class="asset-card">
    <h3>Lighting</h3>
    <p>Neon glow, volumetric lighting, holographic reflections, and dark contrast.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-title">🏆 Final Case Study</div>', unsafe_allow_html=True)

st.success("""
The final output is a complete AI-generated visual identity system for NeonCore AI.
The project demonstrates practical use of AI image generation, advanced prompting, aspect ratio control, and visual consistency across multiple brand assets.
""")