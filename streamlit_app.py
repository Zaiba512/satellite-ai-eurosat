
import streamlit as st
import io
import numpy as np
import matplotlib.pyplot as plt
import cv2

from PIL import Image, ImageEnhance


# ==================================================
# STREAMLIT CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="SATELLITE AI",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================================================
# ORIGINAL DESIGN - STREAMLIT CSS
# ==================================================

tech_css = """
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif !important;
    color: #25245A;
}

[data-testid="stAppViewContainer"] {
    background: #F4F5FF;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

/* GENERAL HEADINGS */

h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    letter-spacing: 1px;
    color: #51439B;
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

#hero h1 {
    color: white !important;
    font-size: 43px;
    font-weight: 800;
    margin: 8px 0;
    opacity: 0;
    animation: titleReveal 0.8s ease forwards;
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

/* SATELLITE ORBIT - ORIGINAL ANIMATION */

.satellite {
    position: absolute;
    left: 8%;
    top: 15%;
    z-index: 5;
    font-size: 58px;
    animation: satelliteOrbit 8s linear infinite;
    pointer-events: none;
}

@keyframes satelliteOrbit {
    0% {
        left: 8%;
        top: 15%;
        transform: rotate(0deg);
    }
    25% {
        left: 88%;
        top: 15%;
        transform: rotate(90deg);
    }
    50% {
        left: 88%;
        top: 78%;
        transform: rotate(180deg);
    }
    75% {
        left: 8%;
        top: 78%;
        transform: rotate(270deg);
    }
    100% {
        left: 8%;
        top: 15%;
        transform: rotate(360deg);
    }
}

/* STATISTICS */

.stat {
    background: white;
    border-radius: 18px;
    padding: 22px 10px;
    text-align: center;
    border: 1px solid #DDDDFB;
    box-shadow: 0 5px 18px rgba(80,70,180,0.09);
    min-height: 105px;
}

.stat h2 {
    color: #6941D9 !important;
    font-size: 31px;
    margin: 5px;
}

.stat p {
    color: #68658B !important;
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

/* ROCKET */

.rocket {
    position: absolute;
    left: 50%;
    bottom: 5px;
    font-size: 82px;
    opacity: 0;
    transform: translateX(-50%);
}

.rocket-section.launch .rocket {
    animation: rocketRise 2.2s ease-in-out infinite;
}

/* ROCKET FIRE */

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

/* ORIGINAL ROCKET MOVEMENT */

@keyframes rocketRise {
    0% {
        bottom: 5px;
        opacity: 0;
        transform: translateX(-50%) scale(0.8);
    }
    12% {
        opacity: 1;
    }
    75% {
        bottom: 125px;
        opacity: 1;
        transform: translateX(-50%) scale(1.1);
    }
    90% {
        bottom: 125px;
        opacity: 0;
    }
    100% {
        bottom: 5px;
        opacity: 0;
        transform: translateX(-50%) scale(0.8);
    }
}

@keyframes rocketFire {
    0%, 8% {
        opacity: 0;
    }
    15%, 75% {
        opacity: 1;
    }
    90%, 100% {
        opacity: 0;
    }
}

@keyframes cloudFloat {
    from {
        transform: translateX(-8px);
    }
    to {
        transform: translateX(8px);
    }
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

/* NAVIGATION */

div[role="radiogroup"] {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 10px;
    background: white;
    border: 1px solid #E2E2FA;
    border-radius: 16px;
    padding: 12px;
}

div[role="radiogroup"] label {
    background: #F0EEFF;
    border: 1px solid #DDDDFB;
    border-radius: 12px;
    padding: 9px 17px;
}

div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(120deg, #51439B, #8064D9);
    color: white !important;
}

div[role="radiogroup"] label p {
    color: inherit !important;
    font-weight: 600;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(120deg, #51439B, #8064D9) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important;
}

.stButton > button:hover {
    opacity: 0.9;
}

/* IMAGE UPLOADER */

[data-testid="stFileUploader"] {
    background: #FAFAFF;
    border: 1px dashed #A9A0DF;
    border-radius: 14px;
    padding: 12px;
}
"""

st.markdown(
    f"<style>{tech_css}</style>",
    unsafe_allow_html=True
)


# ==================================================
# IMAGE INFORMATION FUNCTION
# ==================================================

def get_image_information(image):

    if image is None:
        return None

    original_mode = image.mode
    rgb_image = image.convert("RGB")

    buffer = io.BytesIO()
    rgb_image.save(buffer, format="PNG")

    image_size = len(buffer.getvalue()) / 1024

    return {
        "image": rgb_image,
        "dimensions": f"{image.width} × {image.height} pixels",
        "format": "PNG",
        "mode": original_mode,
        "size": f"{image_size:.2f} KB"
    }


# ==================================================
# IMAGE PROCESSING FUNCTION
# SAME FIVE ORIGINAL OPERATIONS
# ==================================================

def process_image(image, operation):

    if image is None:
        return None, None, None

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

    result_image = Image.fromarray(processed)

    # HISTOGRAM GENERATION

    fig, ax = plt.subplots(figsize=(8, 4))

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

    return original, result_image, fig


# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "uploaded_image": None,
    "image_info": None,
    "processed_result": None,
    "processing_message": "⏳ Upload an image on the Image Processing page first."
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def clear_image():

    st.session_state.uploaded_image = None
    st.session_state.image_info = None
    st.session_state.processed_result = None
    st.session_state.processing_message = "⏳ Upload an image on the Image Processing page first."
    st.session_state.satellite_image_uploader = None


# ==================================================
# ORIGINAL GALAXY HEADER
# ==================================================

st.markdown("""
<div id="hero">

    <div class="satellite">🛰️</div>

    <h1>🌍 SATELLITE AI</h1>

    <h2>Next-Generation Earth Intelligence</h2>

    <p>
        Transform satellite imagery into intelligent insights.
    </p>

</div>
""", unsafe_allow_html=True)


# ==================================================
# ORIGINAL TOP STATISTICS
# ==================================================

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="stat">
        <h2>82.30%</h2>
        <p>🎯 CNN Test Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="stat">
        <h2>10</h2>
        <p>🌎 Land-cover Classes</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="stat">
        <h2>27K</h2>
        <p>🖼️ Dataset Images</p>
    </div>
    """, unsafe_allow_html=True)


st.markdown("## ✨ Explore the AI Platform")


# ==================================================
# PAGE NAVIGATION
# ==================================================

page = st.radio(
    "Navigation",
    [
        "🏠 Home",
        "🎨 Image Processing",
        "🤖 AI Classification",
        "📊 Analytics"
    ],
    horizontal=True,
    label_visibility="collapsed"
)


# ==================================================
# PAGE 1 - HOME
# ==================================================

if page == "🏠 Home":

    st.markdown("""
    <div class="section">

        <h2>Welcome to the Future of Earth Observation 🌍</h2>

        <p>
            Discover an intelligent satellite image analysis
            platform powered by deep learning and computer vision.
        </p>

        <h2>🚀 Platform Features</h2>

        <div class="rocket-section launch" id="rocket-panel">

            <div class="rocket-cloud left">☁️</div>
            <div class="rocket-cloud right">☁️</div>

            <div class="rocket-flame">🔥</div>
            <div class="rocket">🚀</div>

        </div>

        <div class="feature-item">
            🖼️ Image Enhancement and Visualization
        </div>

        <div class="feature-item">
            🔍 Filtering and Edge Detection
        </div>

        <div class="feature-item">
            🌈 Segmentation and Morphological Operations
        </div>

        <div class="feature-item">
            📡 Fourier Transform and Image Compression
        </div>

        <div class="feature-item">
            🎨 Colour, Texture and Shape Analysis
        </div>

        <div class="feature-item">
            🤖 AI-Based Land-cover Classification
        </div>

        <div class="feature-item">
            📊 Model Performance Evaluation
        </div>

    </div>
    """, unsafe_allow_html=True)


# ==================================================
# PAGE 2 - IMAGE PROCESSING
# ==================================================

elif page == "🎨 Image Processing":

    st.markdown("""
    # 🛰️ IMAGE PROCESSING STUDIO

    ### Upload and explore your satellite image

    Upload an image to view its preview, dimensions,
    colour mode and file information.

    ---
    """)

    uploaded_file = st.file_uploader(
        "📤 Upload Satellite Image",
        type=["png", "jpg", "jpeg", "tif", "tiff"],
        key="satellite_image_uploader"
    )

    if uploaded_file is not None:

        try:
            st.session_state.uploaded_image = Image.open(
                io.BytesIO(uploaded_file.getvalue())
            ).copy()

        except Exception as error:
            st.error(f"Could not open this image: {error}")

    left, right = st.columns(2)

    with left:

        st.markdown("### 📤 Uploaded Image")

        if st.session_state.uploaded_image is not None:
            st.image(
                st.session_state.uploaded_image,
                use_container_width=True
            )
        else:
            st.info("Upload an image to see it here.")

    with right:

        st.markdown("### 🖼️ Image Preview")

        if st.session_state.image_info is not None:
            st.image(
                st.session_state.image_info["image"],
                use_container_width=True
            )

        elif st.session_state.uploaded_image is not None:
            st.image(
                st.session_state.uploaded_image.convert("RGB"),
                use_container_width=True
            )

        else:
            st.info("Your image preview will appear here.")

    if st.button("🚀 Process Upload"):

        info = get_image_information(
            st.session_state.uploaded_image
        )

        if info is None:
            st.warning("⚠️ Please upload an image.")

        else:
            st.session_state.image_info = info
            st.success("✅ Image uploaded successfully!")

    if st.session_state.image_info is not None:

        info = st.session_state.image_info

        st.markdown("## 📊 IMAGE INFORMATION")

        a, b = st.columns(2)

        with a:
            st.text_input(
                "Image Dimensions",
                value=info["dimensions"],
                disabled=True
            )

            st.text_input(
                "Original Colour Mode",
                value=info["mode"],
                disabled=True
            )

        with b:
            st.text_input(
                "Preview Format",
                value=info["format"],
                disabled=True
            )

            st.text_input(
                "PNG Preview Size",
                value=info["size"],
                disabled=True
            )

    st.button(
        "🗑️ Clear Image",
        on_click=clear_image
    )


# ==================================================
# PAGE 3 - AI CLASSIFICATION
# ==================================================

elif page == "🤖 AI Classification":

    st.markdown("""
    # 🤖 AI IMAGE ANALYSIS CENTRE

    ### Apply computer vision techniques to satellite images

    Select an operation and analyse the processed image
    along with its intensity histogram.

    ---
    """)

    operation = st.selectbox(
        "🎨 Select Image Processing Technique",
        [
            "Grayscale Conversion",
            "Histogram Equalization",
            "Gaussian Filtering",
            "Image Sharpening",
            "Contrast Enhancement"
        ]
    )

    if st.button("⚡ Process Image"):

        if st.session_state.uploaded_image is None:

            st.session_state.processing_message = (
                "⚠️ Please upload an image on the Image Processing page first."
            )

            st.session_state.processed_result = None

        else:

            original, processed, fig = process_image(
                st.session_state.uploaded_image,
                operation
            )

            st.session_state.processed_result = {
                "original": original,
                "processed": processed,
                "figure": fig
            }

            st.session_state.processing_message = (
                f"✅ Successfully applied: {operation}"
            )

    st.info(st.session_state.processing_message)

    if st.session_state.processed_result is not None:

        result = st.session_state.processed_result

        st.markdown("## 🖼️ IMAGE COMPARISON")

        original_col, processed_col = st.columns(2)

        with original_col:
            st.image(
                result["original"],
                caption="Original Image",
                use_container_width=True
            )

        with processed_col:
            st.image(
                result["processed"],
                caption="Processed Image",
                use_container_width=True
            )

        st.markdown("## 📊 HISTOGRAM ANALYSIS")

        st.pyplot(
            result["figure"],
            use_container_width=True
        )


# ==================================================
# PAGE 4 - ANALYTICS
# ==================================================

elif page == "📊 Analytics":

    st.markdown("""
    # 📊 INTELLIGENT MODEL ANALYTICS

    ### EuroSAT CNN Model Performance

    Explore the evaluation results obtained from
    the trained satellite image classification model.

    ---
    """)

    st.markdown("## 🎯 MODEL PERFORMANCE")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="stat">
            <h2>82.30%</h2>
            <p>🎯 Test Accuracy</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat">
            <h2>0.53066</h2>
            <p>📉 Test Loss</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="stat">
            <h2>18.65 MB</h2>
            <p>💾 CNN Model Size</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## 🖼️ IMAGE QUALITY METRICS")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="stat">
            <h2>638.93</h2>
            <p>📐 Mean Squared Error</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat">
            <h2>20.08</h2>
            <p>🔍 PSNR (dB)</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="stat">
            <h2>0.4031</h2>
            <p>🌈 SSIM</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## ⚡ COMPUTATIONAL PERFORMANCE")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="stat">
            <h2>0.0101 s</h2>
            <p>⏱️ Image Processing Time</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat">
            <h2>0.0025 s</h2>
            <p>🚀 Average Prediction Time</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="stat">
            <h2>2700</h2>
            <p>🧪 Test Images</p>
        </div>
        """, unsafe_allow_html=True)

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

st.markdown("""
<div class="footer">

    <h3>🌍 SATELLITE AI</h3>

    <p>EuroSAT Satellite Image Processing Project</p>

    <p>
        Powered by Python • TensorFlow • OpenCV • Streamlit
    </p>

</div>
""", unsafe_allow_html=True)
