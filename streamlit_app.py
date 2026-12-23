import io

import cv2
import numpy as np
import streamlit as st
from matplotlib.figure import Figure
from PIL import Image, ImageEnhance, ImageOps


# Must be the first Streamlit command
st.set_page_config(page_title="SATELLITE AI", page_icon="🛰️", layout="wide")


# ==================================================
# ORIGINAL PAGE 1 CSS - PRESERVED
# (plus a short Streamlit adapter section at the end)
# ==================================================

tech_css = """
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&display=swap');

.stApp {
    background: #F4F5FF !important;
    color: #25245A !important;
    font-family: 'Poppins', sans-serif !important;
}

/* GENERAL FONTS */
h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    letter-spacing: 1px !important;
}

p, button, input, label {
    font-family: 'Poppins', sans-serif !important;
}

/* GALAXY HEADER */
#hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 12% 22%, white 1px, transparent 3px),
        radial-gradient(circle at 28% 65%, #B9D9FF 2px, transparent 4px),
        radial-gradient(circle at 46% 18%, white 1px, transparent 3px),
        radial-gradient(circle at 65% 45%, #D9C9FF 2px, transparent 4px),
        radial-gradient(circle at 83% 15%, white 2px, transparent 4px),
        radial-gradient(circle at 93% 72%, #B9D9FF 2px, transparent 4px),
        linear-gradient(120deg, #172B55, #354A82, #655D9C);
    border: 1px solid #9BA9D8;
    border-radius: 24px;
    padding: 28px 20px;
    text-align: center;
    min-height: 275px;
    margin-bottom: 22px;
}

/* TITLE ANIMATION */
#hero h1 {
    color: white !important;
    font-size: 43px !important;
    font-weight: 800 !important;
    margin: 8px 0;
    opacity: 0;
    animation: titleReveal 0.8s ease 0s forwards;
}

#hero h2 {
    color: #DDEAFF !important;
    opacity: 0;
    animation: titleReveal 0.8s ease 0.7s forwards;
}

#hero p {
    color: #D0DDF7 !important;
    font-size: 17px;
    opacity: 0;
    animation: titleReveal 0.8s ease 1.4s forwards;
}

@keyframes titleReveal {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* SATELLITE ORBIT AROUND THE BANNER */
.satellite {
    position: absolute;
    left: 8%;
    top: 15%;
    z-index: 5;
    font-size: 58px;
    line-height: 1;
    animation: satelliteOrbit 8s linear infinite;
    pointer-events: none;
}

@keyframes satelliteOrbit {
    0%   { left: 8%;  top: 15%; transform: rotate(0deg); }
    25%  { left: 88%; top: 15%; transform: rotate(90deg); }
    50%  { left: 88%; top: 78%; transform: rotate(180deg); }
    75%  { left: 8%;  top: 78%; transform: rotate(270deg); }
    100% { left: 8%;  top: 15%; transform: rotate(360deg); }
}

/* STATISTICS */
.stat {
    background: white;
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    border: 1px solid #DDDDFB;
    box-shadow: 0 5px 18px rgba(80,70,180,0.09);
    margin-bottom: 8px;
}

.stat h2 {
    color: #6941D9 !important;
    font-size: 31px !important;
    margin: 5px;
    padding: 0 !important;
}

.stat p {
    color: #68658B;
}

/* CONTENT CARD */
.section {
    background: white;
    border-radius: 18px;
    padding: 22px;
    border: 1px solid #E2E2FA;
}

/* ROCKET PANEL */
.rocket-section {
    position: relative;
    overflow: hidden;
    height: 190px;
    border-radius: 14px;
    margin: 15px 0 25px;
    background: linear-gradient(180deg, #EAF6FF, #DCEBFF);
    border: 1px solid #D8E7FA;
}

/* BIGGER ROCKET */
.rocket {
    position: absolute;
    left: 50%;
    bottom: 5px;
    font-size: 82px;
    line-height: 1.3;
    opacity: 0;
    transform: translateX(-50%);
}

.rocket-section.launch .rocket {
    animation: rocketRise 2.2s ease-in-out infinite;
}

/* BIGGER FLAME */
.rocket-flame {
    position: absolute;
    left: 50%;
    bottom: 0;
    font-size: 42px;
    opacity: 0;
    transform: translateX(-50%);
}

.rocket-section.launch .rocket-flame {
    animation: rocketFire 2.2s ease-in-out infinite;
}

/* CLOUDS */
.rocket-cloud {
    position: absolute;
    bottom: 0;
    font-size: 48px;
    animation: cloudFloat 5s ease-in-out infinite alternate;
}

.rocket-cloud.left {
    left: 7%;
}

.rocket-cloud.right {
    right: 7%;
    animation-delay: 1s;
}

/* FAST REPEATED ROCKET LAUNCH */
@keyframes rocketRise {
    0%   { bottom: 5px;   opacity: 0; transform: translateX(-50%) scale(0.8); }
    12%  { opacity: 1; }
    75%  { bottom: 125px; opacity: 1; transform: translateX(-50%) scale(1.1); }
    90%  { bottom: 125px; opacity: 0; }
    100% { bottom: 5px;   opacity: 0; transform: translateX(-50%) scale(0.8); }
}

@keyframes rocketFire {
    0%, 8%    { opacity: 0; }
    15%, 75%  { opacity: 1; }
    90%, 100% { opacity: 0; }
}

/* CLOUD MOVEMENT */
@keyframes cloudFloat {
    from { transform: translateX(-8px); }
    to   { transform: translateX(8px); }
}

/* FEATURES */
.feature-item {
    padding: 12px 5px;
    border-bottom: 1px solid #EEF0FA;
    color: #34345C;
    font-size: 17px;
    font-weight: 600;
}

/* FOOTER */
.footer {
    text-align: center;
    padding: 28px;
    color: #77749B;
}

.footer h3 {
    color: #51439B !important;
}

/* ADDITIONAL PAGE STYLING */
.page-card {
    background: white;
    border: 1px solid #E2E2FA;
    border-radius: 18px;
    padding: 20px;
    margin: 12px 0;
}

.page-heading {
    color: #51439B;
    font-family: 'Cinzel', serif;
}

/* ================= STREAMLIT ADAPTERS ================= */

.block-container,
[data-testid="stMainBlockContainer"] {
    max-width: 1280px;
    padding-top: 4rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

/* Streamlit sets its own font inside markdown, so restore Poppins */
.section, .stat, .footer, .feature-item,
[data-testid="stMarkdownContainer"] li {
    font-family: 'Poppins', sans-serif !important;
}

/* Keep the labels of the read-only boxes readable */
[data-testid="stTextInput"] label p {
    color: #25245A !important;
    opacity: 1 !important;
}

[data-testid="stTextInput"] label {
    opacity: 1 !important;
}

/* Hide the link icons Streamlit adds beside headings */
[data-testid="stHeaderActionElements"] {
    display: none !important;
}

/* Primary buttons (replaces .gr-button-primary) */
[data-testid="stBaseButton-primary"] {
    background: linear-gradient(120deg, #51439B, #8064D9) !important;
    color: white !important;
    border: none !important;
}

[data-testid="stBaseButton-primary"] p {
    color: white !important;
}

/* Upload box and read-only fields as white cards */
[data-testid="stFileUploaderDropzone"],
[data-testid="stTextInput"] input {
    background: white !important;
    border: 1px solid #E2E2FA;
}

[data-testid="stTextInput"] input:disabled {
    color: #25245A !important;
    -webkit-text-fill-color: #25245A !important;
}
"""


# ==================================================
# ORIGINAL ROCKET SCROLL ANIMATION - PRESERVED
# ==================================================

launch_js = """
<script>
(() => {
    if (window.rocketWatcherInstalled) {
        return;
    }
    window.rocketWatcherInstalled = true;

    const watchForRocket = () => {
        const panel = document.getElementById("rocket-panel");

        if (!panel || panel.dataset.watched === "yes") {
            return;
        }

        panel.dataset.watched = "yes";

        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting && !panel.dataset.started) {
                    panel.dataset.started = "yes";

                    setTimeout(() => {
                        panel.classList.add("launch");
                    }, 1000);

                    observer.disconnect();
                }
            });
        }, { threshold: 0.3 });

        observer.observe(panel);
    };

    watchForRocket();

    const pageObserver = new MutationObserver(watchForRocket);

    pageObserver.observe(document.body, {
        childList: true,
        subtree: true
    });
})();
</script>
"""


def render_html(html):
    """Render raw HTML through st.markdown.

    Markdown treats indented lines as code blocks and ends an HTML block at a
    blank line, so both are removed to stop tags showing up as plain text.
    """
    cleaned = "\n".join(line.strip() for line in html.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


def stat_row(stats):
    for column, (value, label) in zip(st.columns(len(stats)), stats):
        with column:
            render_html(f'<div class="stat"><h2>{value}</h2><p>{label}</p></div>')


# ==================================================
# SESSION STATE (shared between all pages)
# ==================================================

WAITING_MESSAGE = "⏳ Waiting for image upload..."
PROCESS_HINT = "⏳ Upload an image on the Image Processing tab first."

DEFAULTS = {
    "uploaded_image": None,
    "status": WAITING_MESSAGE,
    "info_dimensions": "",
    "info_format": "",
    "info_mode": "",
    "info_size": "",
    "result": None,
    "processing_status": PROCESS_HINT,
    "uploader_version": 0,
}

for key, value in DEFAULTS.items():
    st.session_state.setdefault(key, value)


def uploader_key():
    return f"input_image_{st.session_state.uploader_version}"


def open_image(uploaded_file):
    """Return a PIL image, or None if the file cannot be read."""
    try:
        image = Image.open(io.BytesIO(uploaded_file.getvalue()))
        return ImageOps.exif_transpose(image)
    except (OSError, ValueError, Image.DecompressionBombError):
        return None


# ==================================================
# PAGE 2 FUNCTION - IMAGE INFORMATION
# ==================================================

def get_image_information(image):

    if image is None:
        return (
            None,
            "⚠️ Please upload an image.",
            "", "", "", ""
        )

    original_mode = image.mode

    image = image.convert("RGB")

    buffer = io.BytesIO()
    image.save(buffer, format="PNG")

    image_size = len(buffer.getvalue()) / 1024

    return (
        image,
        "✅ Image uploaded successfully!",
        f"{image.width} × {image.height} pixels",
        "PNG",
        original_mode,
        f"{image_size:.2f} KB"
    )


def process_upload():
    uploaded_file = st.session_state.get(uploader_key())
    image = open_image(uploaded_file) if uploaded_file else None

    (
        st.session_state.uploaded_image,
        st.session_state.status,
        st.session_state.info_dimensions,
        st.session_state.info_format,
        st.session_state.info_mode,
        st.session_state.info_size,
    ) = get_image_information(image)


def clear_image():
    for key in (
        "uploaded_image", "status", "info_dimensions",
        "info_format", "info_mode", "info_size",
    ):
        st.session_state[key] = DEFAULTS[key]

    # A new widget key gives a fresh, empty file uploader
    st.session_state.uploader_version += 1


# ==================================================
# PAGE 3 FUNCTION - IMAGE PROCESSING OPERATIONS
# ==================================================

def process_image(image, operation):

    if image is None:
        return (
            None,
            None,
            "⚠️ Please upload an image on Page 2 first."
        )

    original = image.convert("RGB")
    image_array = np.array(original)

    # 1. GRAYSCALE CONVERSION

    if operation == "Grayscale Conversion":

        processed = cv2.cvtColor(
            image_array,
            cv2.COLOR_RGB2GRAY
        )

    # 2. HISTOGRAM EQUALIZATION

    elif operation == "Histogram Equalization":

        gray = cv2.cvtColor(
            image_array,
            cv2.COLOR_RGB2GRAY
        )

        processed = cv2.equalizeHist(gray)

    # 3. GAUSSIAN FILTERING

    elif operation == "Gaussian Filtering":

        processed = cv2.GaussianBlur(
            image_array,
            (5, 5),
            0
        )

    # 4. IMAGE SHARPENING

    elif operation == "Image Sharpening":

        kernel = np.array([
            [0, -1, 0],
            [-1, 5, -1],
            [0, -1, 0]
        ])

        processed = cv2.filter2D(
            image_array,
            -1,
            kernel
        )

    # 5. CONTRAST ENHANCEMENT

    elif operation == "Contrast Enhancement":

        enhanced = ImageEnhance.Contrast(
            original
        ).enhance(1.5)

        processed = np.array(enhanced)

    return (
        original,
        processed,
        f"✅ Successfully applied: {operation}"
    )


def make_histogram(processed):
    # Figure() is used instead of pyplot so figures do not pile up in memory
    fig = Figure(figsize=(8, 4))
    ax = fig.subplots()

    if len(processed.shape) == 2:

        ax.hist(
            processed.ravel(),
            bins=256,
            range=(0, 256)
        )

    else:

        for i, color in enumerate(["red", "green", "blue"]):

            ax.hist(
                processed[:, :, i].ravel(),
                bins=256,
                range=(0, 256),
                color=color,
                alpha=0.4,
                label=color.upper()
            )

        ax.legend()

    ax.set_title("Image Intensity Histogram")
    ax.set_xlabel("Pixel Intensity")
    ax.set_ylabel("Frequency")

    fig.tight_layout()

    return fig


def run_processing():
    original, processed, message = process_image(
        st.session_state.uploaded_image,
        st.session_state.processing_choice
    )

    st.session_state.result = (
        None if processed is None else (original, processed)
    )
    st.session_state.processing_status = message


# ==================================================
# STYLES, HEADER AND STATISTICS
# ==================================================

render_html(f"<style>{tech_css}</style>")

render_html("""
<div id="hero">
    <div class="satellite">🛰️</div>
    <h1>🌍 SATELLITE AI</h1>
    <h2>Next-Generation Earth Intelligence</h2>
    <p>Transform satellite imagery into intelligent insights.</p>
</div>
""")

stat_row([
    ("82.30%", "🎯 CNN Test Accuracy"),
    ("10", "🌎 Land-cover Classes"),
    ("27K", "🖼️ Dataset Images"),
])

st.markdown("## ✨ Explore the AI Platform")

home_tab, processing_tab, ai_tab, analytics_tab = st.tabs([
    "🏠 Home",
    "🎨 Image Processing",
    "🤖 AI Classification",
    "📊 Analytics",
])


# ==================================================
# PAGE 1 - HOME
# ==================================================

with home_tab:

    render_html("""
    <div class="section">
        <h2>Welcome to the Future of Earth Observation 🌍</h2>
        <p>
            Discover an intelligent satellite image analysis
            platform powered by deep learning and computer vision.
        </p>
        <h2>🚀 Platform Features</h2>
        <div class="rocket-section" id="rocket-panel">
            <div class="rocket-cloud left">☁️</div>
            <div class="rocket-cloud right">☁️</div>
            <div class="rocket-flame">🔥</div>
            <div class="rocket">🚀</div>
        </div>
        <div class="feature-item">🖼️ Image Enhancement and Visualization</div>
        <div class="feature-item">🔍 Filtering and Edge Detection</div>
        <div class="feature-item">🌈 Segmentation and Morphological Operations</div>
        <div class="feature-item">📡 Fourier Transform and Image Compression</div>
        <div class="feature-item">🎨 Colour, Texture and Shape Analysis</div>
        <div class="feature-item">🤖 AI-Based Land-cover Classification</div>
        <div class="feature-item">📊 Model Performance Evaluation</div>
    </div>
    """)


# ==================================================
# PAGE 2 - IMAGE PROCESSING
# ==================================================

with processing_tab:

    st.markdown("# 🛰️ IMAGE PROCESSING STUDIO")
    st.markdown("### Upload and explore your satellite image")
    st.markdown(
        "Upload an image to view its preview, dimensions, "
        "colour mode and file information."
    )
    st.markdown("---")

    input_column, preview_column = st.columns(2)

    with input_column:
        uploaded_file = st.file_uploader(
            "📤 Upload Satellite Image",
            type=["png", "jpg", "jpeg", "bmp", "gif", "tif", "tiff", "webp"],
            key=uploader_key()
        )

        if uploaded_file:
            selected_image = open_image(uploaded_file)

            if selected_image is None:
                st.error("This file could not be read as an image.")
            else:
                st.image(selected_image.convert("RGB"), width="stretch")

    with preview_column:
        st.markdown("🖼️ Image Preview")

        if st.session_state.uploaded_image is None:
            st.info("The preview appears here after you press Process Upload.")
        else:
            st.image(st.session_state.uploaded_image, width="stretch")

    st.markdown(st.session_state.status)

    st.markdown("## 📊 IMAGE INFORMATION")

    # These text boxes have no key, so they always show the current value
    left, right = st.columns(2)
    left.text_input(
        "Image Dimensions",
        value=st.session_state.info_dimensions,
        disabled=True
    )
    right.text_input(
        "Preview Format",
        value=st.session_state.info_format,
        disabled=True
    )

    left, right = st.columns(2)
    left.text_input(
        "Original Colour Mode",
        value=st.session_state.info_mode,
        disabled=True
    )
    right.text_input(
        "PNG Preview Size",
        value=st.session_state.info_size,
        disabled=True
    )

    left, right = st.columns(2)
    left.button(
        "🚀 Process Upload",
        type="primary",
        on_click=process_upload,
        width="stretch"
    )
    right.button(
        "🗑️ Clear Image",
        on_click=clear_image,
        width="stretch"
    )


# ==================================================
# PAGE 3 - AI CLASSIFICATION
# ==================================================

with ai_tab:

    st.markdown("# 🤖 AI IMAGE ANALYSIS CENTRE")
    st.markdown("### Apply computer vision techniques to satellite images")
    st.markdown(
        "Select an operation and analyse the processed image "
        "along with its intensity histogram."
    )
    st.markdown("---")

    st.selectbox(
        "🎨 Select Image Processing Technique",
        [
            "Grayscale Conversion",
            "Histogram Equalization",
            "Gaussian Filtering",
            "Image Sharpening",
            "Contrast Enhancement"
        ],
        key="processing_choice"
    )

    st.button(
        "⚡ Process Image",
        type="primary",
        on_click=run_processing,
        width="stretch"
    )

    st.markdown(st.session_state.processing_status)

    st.markdown("## 🖼️ IMAGE COMPARISON")

    original_column, processed_column = st.columns(2)
    original_column.markdown("Original Image")
    processed_column.markdown("Processed Image")

    if st.session_state.result is not None:
        original, processed = st.session_state.result
        original_column.image(original, width="stretch")
        processed_column.image(processed, width="stretch")

    st.markdown("## 📊 HISTOGRAM ANALYSIS")

    if st.session_state.result is not None:
        st.pyplot(make_histogram(st.session_state.result[1]))
    else:
        st.info("The image intensity histogram appears here after processing.")


# ==================================================
# PAGE 4 - ANALYTICS
# ==================================================

with analytics_tab:

    st.markdown("# 📊 INTELLIGENT MODEL ANALYTICS")
    st.markdown("### EuroSAT CNN Model Performance")
    st.markdown(
        "Explore the evaluation results obtained from "
        "the trained satellite image classification model."
    )
    st.markdown("---")

    st.markdown("## 🎯 MODEL PERFORMANCE")
    stat_row([
        ("82.30%", "🎯 Test Accuracy"),
        ("0.53066", "📉 Test Loss"),
        ("18.65 MB", "💾 CNN Model Size"),
    ])

    st.markdown("## 🖼️ IMAGE QUALITY METRICS")
    stat_row([
        ("638.93", "📐 Mean Squared Error"),
        ("20.08", "🔍 PSNR (dB)"),
        ("0.4031", "🌈 SSIM"),
    ])

    st.markdown("## ⚡ COMPUTATIONAL PERFORMANCE")
    stat_row([
        ("0.0101 s", "⏱️ Image Processing Time"),
        ("0.0025 s", "🚀 Average Prediction Time"),
        ("2700", "🧪 Test Images"),
    ])

    st.markdown("""
## 📌 PERFORMANCE SUMMARY

- The trained CNN achieved **82.30% test accuracy**.
- The model contains approximately **18.65 MB** of parameters.
- The test dataset contains **2,700 images**.
- Average prediction time was approximately **0.0025 seconds per image**.

*Metrics shown are from the recorded EuroSAT project evaluation.*
""")


# ==================================================
# ORIGINAL FOOTER
# ==================================================

render_html("""
<div class="footer">
    <h3>🌍 SATELLITE AI</h3>
    <p>EuroSAT Satellite Image Processing Project</p>
    <p>Powered by Python • TensorFlow • OpenCV • Gradio</p>
</div>
""")

# Start the rocket launch watcher (runs in the browser)
st.html(launch_js, unsafe_allow_javascript=True)
