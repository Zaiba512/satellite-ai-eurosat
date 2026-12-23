
import gradio as gr
import io
import numpy as np
import matplotlib.pyplot as plt
import cv2

from PIL import Image, ImageEnhance


# ==================================================
# ORIGINAL PAGE 1 CSS - PRESERVED
# ==================================================

tech_css = """
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&display=swap');

.gradio-container {
    background: #F4F5FF !important;
    color: #25245A !important;
    font-family: 'Poppins', sans-serif !important;
}

/* GENERAL FONTS */
h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    letter-spacing: 1px;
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
    color: white;
    font-size: 43px;
    font-weight: 800;
    margin: 8px 0;
    opacity: 0;
    animation: titleReveal 0.8s ease 0s forwards;
}

#hero h2 {
    color: #DDEAFF;
    opacity: 0;
    animation: titleReveal 0.8s ease 0.7s forwards;
}

#hero p {
    color: #D0DDF7;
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
    padding: 22px;
    text-align: center;
    border: 1px solid #DDDDFB;
    box-shadow: 0 5px 18px rgba(80,70,180,0.09);
}

.stat h2 {
    color: #6941D9;
    font-size: 31px;
    margin: 5px;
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

/* CLOUD MOVEMENT */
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
    color: #51439B;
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

.gr-button-primary {
    background: linear-gradient(120deg, #51439B, #8064D9) !important;
    color: white !important;
    border: none !important;
}

"""


# ==================================================
# ORIGINAL ROCKET SCROLL ANIMATION - PRESERVED
# ==================================================

launch_js = """
() => {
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
}
"""


# ==================================================
# PAGE 2 FUNCTION - IMAGE INFORMATION
# ==================================================

def get_image_information(image):

    if image is None:
        return (
            None, None,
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
        image,
        "✅ Image uploaded successfully!",
        f"{image.width} × {image.height} pixels",
        "PNG",
        original_mode,
        f"{image_size:.2f} KB"
    )


def clear_image():

    return (
        None,
        None,
        None,
        "⏳ Waiting for image upload...",
        "", "", "", ""
    )


# ==================================================
# PAGE 3 FUNCTION - IMAGE PROCESSING OPERATIONS
# ==================================================

def process_image(image, operation):

    if image is None:
        return (
            None,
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

    return (
        original,
        result_image,
        fig,
        f"✅ Successfully applied: {operation}"
    )


# ==================================================
# MAIN GRADIO APPLICATION
# ==================================================

with gr.Blocks(title="SATELLITE AI") as demo:

    # SHARED IMAGE STATE
    uploaded_image = gr.State(value=None)

    # --------------------------------------------------
    # ORIGINAL PAGE 1 HEADER - UNCHANGED
    # --------------------------------------------------

    gr.HTML("""
    <div id="hero">

        <div class="satellite">🛰️</div>

        <h1>🌍 SATELLITE AI</h1>

        <h2>Next-Generation Earth Intelligence</h2>

        <p>
            Transform satellite imagery into intelligent insights.
        </p>

    </div>
    """)

    # ORIGINAL STATISTICS - UNCHANGED

    with gr.Row():

        gr.HTML("""
        <div class="stat">
            <h2>82.30%</h2>
            <p>🎯 CNN Test Accuracy</p>
        </div>
        """)

        gr.HTML("""
        <div class="stat">
            <h2>10</h2>
            <p>🌎 Land-cover Classes</p>
        </div>
        """)

        gr.HTML("""
        <div class="stat">
            <h2>27K</h2>
            <p>🖼️ Dataset Images</p>
        </div>
        """)

    gr.Markdown("## ✨ Explore the AI Platform")

    with gr.Tabs():

        # ==================================================
        # PAGE 1 - HOME (ORIGINAL CONTENT UNCHANGED)
        # ==================================================

        with gr.Tab("🏠 Home"):

            gr.HTML("""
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
            """)


        # ==================================================
        # PAGE 2 - IMAGE PROCESSING
        # ==================================================

        with gr.Tab("🎨 Image Processing"):

            gr.Markdown("""
            # 🛰️ IMAGE PROCESSING STUDIO

            ### Upload and explore your satellite image

            Upload an image to view its preview, dimensions,
            colour mode and file information.
            """)

            gr.Markdown("---")

            with gr.Row():

                input_image = gr.Image(
                    type="pil",
                    label="📤 Upload Satellite Image",
                    sources=["upload"]
                )

                output_image = gr.Image(
                    label="🖼️ Image Preview",
                    interactive=False
                )

            status = gr.Markdown(
                "⏳ Waiting for image upload..."
            )

            gr.Markdown("## 📊 IMAGE INFORMATION")

            with gr.Row():

                info_dimensions = gr.Textbox(
                    label="Image Dimensions",
                    interactive=False
                )

                info_format = gr.Textbox(
                    label="Preview Format",
                    interactive=False
                )

            with gr.Row():

                info_mode = gr.Textbox(
                    label="Original Colour Mode",
                    interactive=False
                )

                info_size = gr.Textbox(
                    label="PNG Preview Size",
                    interactive=False
                )

            with gr.Row():

                process_upload_btn = gr.Button(
                    "🚀 Process Upload",
                    variant="primary"
                )

                clear_btn = gr.Button(
                    "🗑️ Clear Image"
                )

            process_upload_btn.click(
                fn=get_image_information,
                inputs=input_image,
                outputs=[
                    uploaded_image,
                    output_image,
                    status,
                    info_dimensions,
                    info_format,
                    info_mode,
                    info_size
                ]
            )

            clear_btn.click(
                fn=clear_image,
                inputs=None,
                outputs=[
                    input_image,
                    uploaded_image,
                    output_image,
                    status,
                    info_dimensions,
                    info_format,
                    info_mode,
                    info_size
                ]
            )


        # ==================================================
        # PAGE 3 - AI CLASSIFICATION
        # ==================================================

        with gr.Tab("🤖 AI Classification"):

            gr.Markdown("""
            # 🤖 AI IMAGE ANALYSIS CENTRE

            ### Apply computer vision techniques to satellite images

            Select an operation and analyse the processed image
            along with its intensity histogram.
            """)

            gr.Markdown("---")

            processing_choice = gr.Dropdown(
                choices=[
                    "Grayscale Conversion",
                    "Histogram Equalization",
                    "Gaussian Filtering",
                    "Image Sharpening",
                    "Contrast Enhancement"
                ],
                label="🎨 Select Image Processing Technique",
                value="Grayscale Conversion"
            )

            process_btn = gr.Button(
                "⚡ Process Image",
                variant="primary"
            )

            processing_status = gr.Markdown(
                "⏳ Upload an image on the Image Processing tab first."
            )

            gr.Markdown("## 🖼️ IMAGE COMPARISON")

            with gr.Row():

                original_output = gr.Image(
                    label="Original Image",
                    interactive=False
                )

                processed_output = gr.Image(
                    label="Processed Image",
                    interactive=False
                )

            gr.Markdown("## 📊 HISTOGRAM ANALYSIS")

            histogram_output = gr.Plot(
                label="Image Intensity Histogram"
            )

            process_btn.click(
                fn=process_image,
                inputs=[
                    uploaded_image,
                    processing_choice
                ],
                outputs=[
                    original_output,
                    processed_output,
                    histogram_output,
                    processing_status
                ]
            )


        # ==================================================
        # PAGE 4 - ANALYTICS
        # ==================================================

        with gr.Tab("📊 Analytics"):

            gr.Markdown("""
            # 📊 INTELLIGENT MODEL ANALYTICS

            ### EuroSAT CNN Model Performance

            Explore the evaluation results obtained from
            the trained satellite image classification model.
            """)

            gr.Markdown("---")

            gr.Markdown("## 🎯 MODEL PERFORMANCE")

            with gr.Row():

                gr.HTML("""
                <div class="stat">
                    <h2>82.30%</h2>
                    <p>🎯 Test Accuracy</p>
                </div>
                """)

                gr.HTML("""
                <div class="stat">
                    <h2>0.53066</h2>
                    <p>📉 Test Loss</p>
                </div>
                """)

                gr.HTML("""
                <div class="stat">
                    <h2>18.65 MB</h2>
                    <p>💾 CNN Model Size</p>
                </div>
                """)

            gr.Markdown("## 🖼️ IMAGE QUALITY METRICS")

            with gr.Row():

                gr.HTML("""
                <div class="stat">
                    <h2>638.93</h2>
                    <p>📐 Mean Squared Error</p>
                </div>
                """)

                gr.HTML("""
                <div class="stat">
                    <h2>20.08</h2>
                    <p>🔍 PSNR (dB)</p>
                </div>
                """)

                gr.HTML("""
                <div class="stat">
                    <h2>0.4031</h2>
                    <p>🌈 SSIM</p>
                </div>
                """)

            gr.Markdown("## ⚡ COMPUTATIONAL PERFORMANCE")

            with gr.Row():

                gr.HTML("""
                <div class="stat">
                    <h2>0.0101 s</h2>
                    <p>⏱️ Image Processing Time</p>
                </div>
                """)

                gr.HTML("""
                <div class="stat">
                    <h2>0.0025 s</h2>
                    <p>🚀 Average Prediction Time</p>
                </div>
                """)

                gr.HTML("""
                <div class="stat">
                    <h2>2700</h2>
                    <p>🧪 Test Images</p>
                </div>
                """)

            gr.Markdown("""
            ## 📌 PERFORMANCE SUMMARY

            - The trained CNN achieved **82.30% test accuracy**.
            - The model contains approximately **18.65 MB** of parameters.
            - The test dataset contains **2,700 images**.
            - Average prediction time was approximately **0.0025 seconds per image**.

            *Metrics shown are from the recorded EuroSAT project evaluation.*
            """)


    # ==================================================
    # ORIGINAL FOOTER - UNCHANGED
    # ==================================================

    gr.HTML("""
    <div class="footer">

        <h3>🌍 SATELLITE AI</h3>

        <p>EuroSAT Satellite Image Processing Project</p>

        <p>
            Powered by Python • TensorFlow • OpenCV • Gradio
        </p>

    </div>
    """)

    # ORIGINAL PAGE LOAD JAVASCRIPT

    demo.load(
        fn=None,
        inputs=None,
        outputs=None,
        js=launch_js
    )


# ==================================================
# LAUNCH APPLICATION - ONLY ONE LAUNCH
# ==================================================

demo.launch(
    share=True,
    theme=gr.themes.Soft(),
    css=tech_css
)
