import io
import numpy as np
import matplotlib.pyplot as plt
import cv2
import streamlit as st

from PIL import Image, ImageEnhance


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="SATELLITE AI",
    page_icon="🛰️",
    layout="wide"
)


# ==================================================
# ORIGINAL DESIGN - ADAPTED FROM THE GRADIO VERSION
# ==================================================

tech_css = """
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: #F4F5FF;
    color: #25245A;
}

h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    letter-spacing: 1px;
    color: #51439B;
}

p, label, button, input {
    font-family: 'Poppins', sans-serif;
}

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
    min-height: 245px;
    margin-bottom: 22px;
}

#hero h1 {
    color: white !important;
    font-size: 43px;
    font-weight: 800;
    margin: 8px 0;
    animation: titleReveal 0.8s ease forwards;
}

#hero h2 {
    color: #DDEAFF !important;
    animation: titleReveal 0.8s ease 0.4s both;
}

#hero p {
    color: #D0DDF7;
    font-size: 17px;
    animation: titleReveal 0.8s ease 0.8s both;
}

@keyframes titleReveal {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

.satellite {
    font-size: 48px;
    animation: satelliteFloat 5s ease-in-out infinite alternate;
}

@keyframes satelliteFloat {
    from { transform: translateX(-18px) rotate(-8deg); }
    to { transform: translateX(18px) rotate(8deg); }
}

.stat {
    background: white;
    border-radius: 18px;
    padding: 18px 10px;
    text-align: center;
    border: 1px solid #DDDDFB;
    box-shadow: 0 5px 18px rgba(80,70,180,0.09);
    min-height: 105px;
}

.stat h2 {
    color: #6941D9 !important;
    font-size: 29px;
    margin: 5px;
}

.stat p {
    color: #68658B;
    margin: 5px;
}

.section {
    background: white;
    border-radius: 18px;
    padding: 22px;
    border: 1px solid #E2E2FA;
}

.rocket-section {
    position: relative;
    overflow: hidden;
    height: 170px;
    border-radius: 14px;
    margin: 15px 0 25px;
    background: linear-gradient(180deg, #EAF6FF, #DCEBFF);
    border: 1px solid #D8E7FA;
    text-align: center;
}

.rocket {
    font-size: 72px;
    animation: rocketRise 3s ease-in-out infinite;
}

@keyframes rocketRise {
    0% { transform: translateY(45px); opacity: 0.2; }
    65% { transform: translateY(-30px); opacity: 1; }
    100% { transform: translateY(-55px); opacity: 0.1; }
}

.feature-item {
    padding: 12px 5px;
    border-bottom: 1px solid #EEF0FA;
    color: #34345C;
    font-size: 16px;
    font-weight: 600;
}

.page-card {
    background: white;
    border: 1px solid #E2E2FA;
    border-radius: 18px;
    padding: 20px;
    margin: 12px 0;
}

div.stButton > button {
    background: linear-gradient(120deg, #51439B, #8064D9);
    color: white;
    border: none;
    border-radius: 10px;
    font-family: 'Poppins', sans-serif;
}

div.stButton > button:hover {
    color: white;
    border: 1px solid #51439B;
}

.footer {
    text-align: center;
    padding: 25px;
    color: #77749B;
    margin-top: 25px;
}

.footer h3 {
    color: #51439B;
}
"""

st.markdown(f"<style>{tech_css}</style>", unsafe_allow_html=True)


# ==================================================
# SESSION STATE
# ==================================================

if "uploaded_image" not in st.session_state:
    st.session_state.uploaded_image = None

if "image_info" not in st.session_state:
    st.session_state.image_info = None


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def get_image_information(image):
    """Prepare the uploaded image and return its information."""
    if image is None:
        return None

    original_mode = image.mode
    rgb_image = image.convert("RGB")

    buffer = io.BytesIO()
    rgb_image.save(buffer, format="PNG")
    image_size = len(buffer.getvalue()) / 1024

    return {
        "image": rgb_image,
        "dimensions": f"{rgb_image.width} × {rgb_image.height} pixels",
        "format": "PNG",
        "mode": original_mode,
        "size": f"{image_size:.2f} KB"
    }


def process_image(image, operation):
    """Apply one of the five image-processing operations."""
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
        enhanced = ImageEnhance.Contrast(original).enhance(1.5)
        processed = np.array(enhanced)

    else:
        processed = image_array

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
# HEADER AND PROJECT STATISTICS
# ==================================================

st.markdown("""
<div id="hero">
    <div class="satellite">🛰️</div>
    <h1>🌍 SATELLITE AI</h1>
    <h2>Next-Generation Earth Intelligence</h2>
    <p>Transform satellite imagery into intelligent insights.</p>
</div>
""", unsafe_allow_html=True)

stat1, stat2, stat3 = st.columns(3)

with stat1:
    st.markdown("""
    <div class="stat">
        <h2>82.30%</h2>
        <p>🎯 CNN Test Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

with stat2:
    st.markdown("""
    <div class="stat">
        <h2>10</h2>
        <p>🌎 Land-cover Classes</p>
    </div>
    """, unsafe_allow_html=True)

with stat3:
    st.markdown("""
    <div class="stat">
        <h2>27K</h2>
        <p>🖼️ Dataset Images</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("## ✨ Explore the AI Platform")


# ==================================================
# FOUR DASHBOARD TABS
# ==================================================

home_tab, image_tab, ai_tab, analytics_tab = st.tabs([
    "🏠 Home",
    "🎨 Image Processing",
    "🤖 AI Classification",
    "📊 Analytics"
])


# ==================================================
# PAGE 1 - HOME
# ==================================================

with home_tab:
    st.markdown("""
    <div class="section">
        <h2>Welcome to the Future of Earth Observation 🌍</h2>
        <p>
            Discover an intelligent satellite image analysis
            platform powered by deep learning and computer vision.
        </p>
        <h2>🚀 Platform Features</h2>
        <div class="rocket-section">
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
    """, unsafe_allow_html=True)


# ==================================================
# PAGE 2 - IMAGE PROCESSING
# ==================================================

with image_tab:
    st.markdown("""
    # 🛰️ IMAGE PROCESSING STUDIO
    ### Upload and explore your satellite image

    Upload an image to view its preview, dimensions,
    colour mode and file information.
    """)

    st.markdown("---")

    uploaded_file = st.file_uploader(
        "📤 Upload Satellite Image",
        type=["png", "jpg", "jpeg", "tif", "tiff"],
        key="satellite_image_uploader"
    )

    if uploaded_file is not None:
        try:
            current_image = Image.open(uploaded_file)
            st.image(
                current_image,
                caption="Uploaded satellite image",
                use_container_width=True
            )

            if st.button("🚀 Process Upload", key="process_upload"):
                info = get_image_information(current_image)
                st.session_state.uploaded_image = info["image"]
                st.session_state.image_info = info
                st.success("✅ Image uploaded successfully!")

        except Exception as error:
            st.error(f"Could not open the uploaded image: {error}")

    if st.session_state.image_info is not None:
        info = st.session_state.image_info

        st.markdown("## 📊 IMAGE INFORMATION")

        col1, col2 = st.columns(2)
        with col1:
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

        with col2:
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

    if st.button("🗑️ Clear Image", key="clear_image"):
        st.session_state.uploaded_image = None
        st.session_state.image_info = None
        st.rerun()

    if st.session_state.uploaded_image is None:
        st.info("⏳ Upload an image and click Process Upload to use it in the AI Classification tab.")


# ==================================================
# PAGE 3 - AI CLASSIFICATION / IMAGE OPERATIONS
# ==================================================

with ai_tab:
    st.markdown("""
    # 🤖 AI IMAGE ANALYSIS CENTRE
    ### Apply computer vision techniques to satellite images

    Select an operation and analyse the processed image
    along with its intensity histogram.
    """)

    st.markdown("---")

    processing_choice = st.selectbox(
        "🎨 Select Image Processing Technique",
        [
            "Grayscale Conversion",
            "Histogram Equalization",
            "Gaussian Filtering",
            "Image Sharpening",
            "Contrast Enhancement"
        ]
    )

    if st.button("⚡ Process Image", key="run_processing"):
        if st.session_state.uploaded_image is None:
            st.warning("⚠️ Please upload and process an image on the Image Processing tab first.")
        else:
            original, processed, fig = process_image(
                st.session_state.uploaded_image,
                processing_choice
            )

            st.success(f"✅ Successfully applied: {processing_choice}")

            st.markdown("## 🖼️ IMAGE COMPARISON")
            col1, col2 = st.columns(2)

            with col1:
                st.image(
                    original,
                    caption="Original Image",
                    use_container_width=True
                )

            with col2:
                st.image(
                    processed,
                    caption="Processed Image",
                    use_container_width=True
                )

            st.markdown("## 📊 HISTOGRAM ANALYSIS")
            st.pyplot(fig)
            plt.close(fig)

    if st.session_state.uploaded_image is None:
        st.info("⏳ Upload an image on the Image Processing tab first.")


# ==================================================
# PAGE 4 - ANALYTICS
# ==================================================

with analytics_tab:
    st.markdown("""
    # 📊 INTELLIGENT MODEL ANALYTICS
    ### EuroSAT CNN Model Performance

    Explore the evaluation results obtained from
    the trained satellite image classification model.
    """)

    st.markdown("---")
    st.markdown("## 🎯 MODEL PERFORMANCE")

    a1, a2, a3 = st.columns(3)

    with a1:
        st.markdown("""
        <div class="stat">
            <h2>82.30%</h2>
            <p>🎯 Test Accuracy</p>
        </div>
        """, unsafe_allow_html=True)

    with a2:
        st.markdown("""
        <div class="stat">
            <h2>0.53066</h2>
            <p>📉 Test Loss</p>
        </div>
        """, unsafe_allow_html=True)

    with a3:
        st.markdown("""
        <div class="stat">
            <h2>18.65 MB</h2>
            <p>💾 CNN Model Size</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## 🖼️ IMAGE QUALITY METRICS")

    q1, q2, q3 = st.columns(3)

    with q1:
        st.markdown("""
        <div class="stat">
            <h2>638.93</h2>
            <p>📐 Mean Squared Error</p>
        </div>
        """, unsafe_allow_html=True)

    with q2:
        st.markdown("""
        <div class="stat">
            <h2>20.08</h2>
            <p>🔍 PSNR (dB)</p>
        </div>
        """, unsafe_allow_html=True)

    with q3:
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
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    <h3>🌍 SATELLITE AI</h3>
    <p>EuroSAT Satellite Image Processing Project</p>
    <p>Powered by Python • TensorFlow • OpenCV • Streamlit</p>
</div>
""", unsafe_allow_html=True)
