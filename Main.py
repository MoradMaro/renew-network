import base64
import pathlib

import streamlit as st

st.set_page_config(page_title="Renew Health & Wellness Clinics", layout="wide")

# the page fills the browser edge to edge
st.markdown(
    """
    <style>
      .stApp { background: #05090b; }
      .stApp, [data-testid="stMain"] { overflow: hidden !important; }
      header[data-testid="stHeader"] { display: none; }
      [data-testid="stMainBlockContainer"], .block-container { padding: 0 !important; max-width: 100% !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      iframe { display: block; height: 100vh !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

here = pathlib.Path(__file__).parent
page = (here / "index.html").read_text(encoding="utf-8")

# put a file called music.mp3 next to this one and the page plays it (after the first click, as browsers require)
music = here / "music.mp3"
if music.exists():
    data = base64.b64encode(music.read_bytes()).decode("ascii")
    page = page.replace("/*MUSIC*/", f"window.RENEW_MUSIC='data:audio/mpeg;base64,{data}';")

st.iframe(page, height=820)
