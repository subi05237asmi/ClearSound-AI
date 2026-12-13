
import streamlit as st
import plotly.graph_objects as go
import numpy as np

from audio_processor import process_audio


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ClearSound AI",
    page_icon="🎧",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: linear-gradient(
        135deg,
        #080D1B,
        #11152B,
        #17132F
    );
    color: white;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Headings */
h1, h2, h3 {
    color: #FFFFFF !important;
}

/* Paragraphs and labels */
p, label, .stMarkdown {
    color: #D0D3E8;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #171B32,
        #202044
    );
    border-right: 1px solid #38395E;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* Hero section */
.hero {
    background: linear-gradient(
        120deg,
        #29205C,
        #182B55,
        #152C3F
    );
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #454477;
    margin-bottom: 25px;
}

.hero-subtitle {
    color: #C6B8FF !important;
    font-size: 19px;
    font-weight: 600;
}

.hero-description {
    color: #D0D3E8 !important;
    font-size: 15px;
}

/* Metric cards */
.metric-card {
    background: #1A1D38;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #38395E;
    min-height: 115px;
}

.metric-label {
    color: #AAAED0;
    font-size: 14px;
}

.metric-value {
    font-size: 25px;
    font-weight: bold;
    color: #BBA7FF;
    margin-top: 8px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #7357E8,
        #3E8BFF
    );
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 20px;
    font-weight: bold;
    width: 100%;
    min-height: 45px;
}

.stButton > button:hover {
    border: 1px solid #BCA8FF;
    color: white;
}

/* Download button */
.stDownloadButton > button {
    background: linear-gradient(
        90deg,
        #7357E8,
        #3E8BFF
    );
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
}

/* File uploader */
div[data-testid="stFileUploader"] {
    background: #171B32;
    padding: 15px;
    border-radius: 15px;
    border: 1px dashed #7771C8;
}

/* Slider accent */
.stSlider [data-baseweb="slider"] {
    color: #9277FF;
}

/* Divider */
hr {
    border-color: #38395E;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HERO HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🎧 ClearSound AI</h1>
</div>
""", unsafe_allow_html=True)

st.markdown(
    '<p class="hero-subtitle">Intelligent Audio Noise Reduction</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="hero-description">'
    'Transform noisy recordings into clearer audio '
    'using Python-based audio processing.'
    '</p>',
    unsafe_allow_html=True
)


# ==========================================
# SIDEBAR SETTINGS
# ==========================================

with st.sidebar:

    st.title("🎛️ Control Panel")

    st.write("Audio processing settings")

    noise_strength = st.slider(
        "Noise Reduction Strength",
        min_value=0.0,
        max_value=1.0,
        value=0.8,
        step=0.1
    )

    st.caption(
        "Higher values apply stronger noise suppression."
    )

    st.divider()

    st.markdown("### Supported Formats")

    st.write("🎵 WAV")
    st.write("🎵 MP3")

    st.divider()

    st.markdown("### About")

    st.write(
        "ClearSound AI reduces background noise "
        "from audio recordings."
    )

    st.divider()

    st.caption(
        "ClearSound AI | B.Tech CSE Mini Project"
    )


# ==========================================
# AUDIO UPLOAD
# ==========================================

st.subheader("📂 Upload Your Audio")

uploaded_file = st.file_uploader(
    "Choose an audio recording",
    type=["wav", "mp3"]
)


# ==========================================
# WAVEFORM FUNCTION
# ==========================================

def create_waveform(audio, sample_rate, title):

    max_points = 5000

    step = max(
        1,
        len(audio) // max_points
    )

    displayed_audio = audio[::step]

    time_axis = (
        np.arange(len(displayed_audio))
        * step
        / sample_rate
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=time_axis,
            y=displayed_audio,
            mode="lines",
            line=dict(
                color="#9B82FF",
                width=1
            ),
            name="Audio waveform"
        )
    )

    fig.update_layout(
        title=title,
        paper_bgcolor="#171B32",
        plot_bgcolor="#171B32",
        font=dict(color="white"),
        xaxis_title="Time (seconds)",
        yaxis_title="Amplitude",
        height=300,
        margin=dict(
            l=20,
            r=20,
            t=50,
            b=30
        )
    )

    return fig


# ==========================================
# ORIGINAL AUDIO
# ==========================================

if uploaded_file is not None:

    audio_bytes = uploaded_file.getvalue()

    # Identify uploaded file
    file_signature = (
        uploaded_file.name,
        len(audio_bytes)
    )

    if st.session_state.get("current_file") != file_signature:

        st.session_state.pop("result", None)

        st.session_state["current_file"] = file_signature

    st.success(
        f"Uploaded successfully: {uploaded_file.name}"
    )

    st.subheader("🎵 Original Audio")

    audio_format = (
        "audio/mpeg"
        if uploaded_file.name.lower().endswith(".mp3")
        else "audio/wav"
    )

    st.audio(
        audio_bytes,
        format=audio_format
    )

    # ======================================
    # PROCESS AUDIO
    # ======================================

    if st.button(
        "✨ Remove Background Noise",
        type="primary"
    ):

        try:

            with st.spinner(
                "Processing audio... Please wait."
            ):

                result = process_audio(
                    audio_bytes,
                    noise_strength
                )

                st.session_state["result"] = result

            st.success(
                "Audio noise reduction completed!"
            )

        except Exception as error:

            st.error(
                f"Audio processing failed: {error}"
            )


# ==========================================
# DISPLAY PROCESSED AUDIO
# ==========================================

if "result" in st.session_state:

    result = st.session_state["result"]

    st.divider()

    st.header("📊 Audio Analysis Dashboard")

    # ======================================
    # METRIC CARDS
    # ======================================

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                Audio Duration
            </div>
            <div class="metric-value">
                {result['duration']:.2f} sec
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                Processing Time
            </div>
            <div class="metric-value">
                {result['processing_time']:.2f} sec
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                Sample Rate
            </div>
            <div class="metric-value">
                {result['sample_rate']} Hz
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ======================================
    # WAVEFORM COMPARISON
    # ======================================

    st.subheader("📈 Before and After Comparison")

    col1, col2 = st.columns(2)

    with col1:

        st.plotly_chart(
            create_waveform(
                result["original_audio"],
                result["sample_rate"],
                "Original Audio"
            ),
            use_container_width=True
        )

    with col2:

        st.plotly_chart(
            create_waveform(
                result["audio"],
                result["sample_rate"],
                "Cleaned Audio"
            ),
            use_container_width=True
        )

    # ======================================
    # CLEANED AUDIO
    # ======================================

    st.divider()

    st.header("🎧 Cleaned Audio")

    st.audio(
        result["wav_bytes"],
        format="audio/wav"
    )

    st.download_button(
        label="⬇️ Download Clean Audio",
        data=result["wav_bytes"],
        file_name="ClearSound_Cleaned.wav",
        mime="audio/wav"
    )

    # ======================================
    # AUDIO MEASUREMENTS
    # ======================================

    st.divider()

    st.subheader("🔬 Audio Measurements")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Original RMS Amplitude",
            f"{result['original_rms']:.5f}"
        )

    with col2:
        st.metric(
            "Cleaned RMS Amplitude",
            f"{result['cleaned_rms']:.5f}"
        )

    st.caption(
        "RMS measures signal energy. A lower RMS alone "
        "does not prove that more background noise was removed."
    )

    st.info(
        "Listen to both recordings to check whether "
        "background noise has been reduced without "
        "damaging the main voice."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<center>

**ClearSound AI**

Intelligent Audio Noise Reduction System

Built with Python and Streamlit

</center>
""", unsafe_allow_html=True)
