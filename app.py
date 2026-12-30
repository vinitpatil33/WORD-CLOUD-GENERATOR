import streamlit as st
from wordcloud import WordCloud, STOPWORDS
import numpy as np
from PIL import Image
import requests
from bs4 import BeautifulSoup
import io
from urllib.parse import quote

st.set_page_config(page_title="Creative WordCloud Generator", page_icon="🌈", layout="wide")

st.title("🌈 Creative WordCloud Generator")
st.write("Generate stylish word clouds from **text or topics** with shapes, colors, and fonts — all free!")

# --- Input mode ---
mode = st.radio("Choose Input Mode:", ["Text", "Topic (Wikipedia)"])

if mode == "Text":
    text = st.text_area("Paste your text here:", height=200)
else:
    topic = st.text_input("Enter a topic (e.g. Artificial Intelligence):")
    text = ""
    if topic:
        url = f"https://en.wikipedia.org/wiki/{quote(topic.strip().replace(' ', '_'), safe='')}"
        try:
            page = requests.get(url, timeout=10)
            page.raise_for_status()
            soup = BeautifulSoup(page.text, "html.parser")
            text = " ".join(p.get_text() for p in soup.find_all("p"))
            if not text.strip():
                st.warning("No article text found. Try another topic.")
                st.stop()
            st.success(f"Fetched text from Wikipedia for '{topic}' ✅")
        except requests.RequestException:
            st.error("Could not fetch data. Try another topic.")

# --- Upload mask (optional shape) ---
mask_file = st.file_uploader("Upload a PNG/JPG mask for custom shape (optional):", type=["png","jpg","jpeg"])
mask = None
if mask_file:
    try:
        with Image.open(mask_file) as source:
            if source.width * source.height > 12_000_000:
                raise ValueError
            source.thumbnail((1600, 1600))
            rgba = source.convert("RGBA")
            canvas = Image.new("RGB", source.size, "white")
            canvas.paste(rgba, mask=rgba.getchannel("A"))
            mask = np.array(canvas)
            if np.all(mask == 255):
                raise ValueError
    except (OSError, ValueError, Image.DecompressionBombError):
        st.error("Use a readable mask up to 12 megapixels with visible non-white areas.")
        st.stop()

# --- Settings ---
col1, col2 = st.columns(2)
with col1:
    bg_color = st.color_picker("Background Color", "#000000")
    contour_color = st.color_picker("Contour Color", "#FF0000")
with col2:
    colormap = st.selectbox("Color Map", ["viridis","plasma","magma","cool","coolwarm","inferno"])
    max_words = st.slider("Max Words", 50, 500, 200)

# --- Generate Button ---
if st.button("✨ Generate WordCloud"):
    if text.strip() == "":
        st.warning("Please enter text or topic first.")
    else:
        stopwords = set(STOPWORDS)
        wc = WordCloud(
            background_color=bg_color,
            mask=mask,
            stopwords=stopwords,
            contour_width=2,
            contour_color=contour_color,
            colormap=colormap,
            max_words=max_words
        )
        try:
            wc.generate(text)
        except ValueError:
            st.warning("Try adding more descriptive words or using a mask with more space.")
            st.stop()

        image = wc.to_image()
        st.image(image)

        buf = io.BytesIO()
        image.save(buf, format="PNG")
        st.download_button("⬇️ Download WordCloud", data=buf.getvalue(), file_name="wordcloud.png", mime="image/png")
