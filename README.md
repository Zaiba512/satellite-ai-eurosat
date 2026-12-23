# satellite-ai-eurosat
Satellite Image Processing and Land Cover Analysis using CNN
# 🌍 Satellite AI – EuroSAT Image Processing and Land-Cover Analysis

## 📌 Project Overview

Satellite AI is an image-processing and land-cover analysis project developed using the EuroSAT satellite image dataset.

The project demonstrates digital image-processing techniques and the application of a Convolutional Neural Network (CNN) for satellite image classification. It also provides an interactive web-based dashboard built using Streamlit.

## 🎯 Project Objectives

- Explore and analyse satellite images from the EuroSAT dataset.
- Implement different digital image-processing techniques.
- Improve image quality through enhancement, filtering and sharpening.
- Develop and evaluate a CNN model for land-cover classification.
- Build and deploy an interactive web application.

## 📂 Dataset Description

The project uses the EuroSAT satellite image dataset.

- **Total images used:** 27,000
- **Image dimensions:** 64 × 64 pixels
- **Image format:** RGB
- **Number of classes:** 10

### Land-Cover Classes

1. AnnualCrop
2. Forest
3. HerbaceousVegetation
4. Highway
5. Industrial
6. Pasture
7. PermanentCrop
8. Residential
9. River
10. SeaLake

### Dataset Split

| Dataset | Number of Images |
|---|---:|
| Training | 18,900 |
| Validation | 5,400 |
| Testing | 2,700 |
| **Total** | **27,000** |

## 🖼️ Image Processing Techniques

The application demonstrates the following operations:

1. **Grayscale Conversion** – Converts colour images into grayscale.
2. **Histogram Equalization** – Enhances image contrast.
3. **Gaussian Filtering** – Reduces image noise and smooths details.
4. **Image Sharpening** – Enhances edges and fine details.
5. **Contrast Enhancement** – Improves the visibility of image features.

## 🤖 CNN-Based Classification

A Convolutional Neural Network (CNN) was developed and trained using the labelled EuroSAT images.

The model learns visual patterns from satellite images to distinguish between the ten land-cover categories.

## 📊 Model Performance and Evaluation

| Metric | Result |
|---|---:|
| CNN Test Accuracy | 82.30% |
| Test Loss | 0.53066 |
| Model Size | 18.65 MB |
| MSE | 638.93 |
| PSNR | 20.08 dB |
| SSIM | 0.4031 |
| Average Prediction Time | 0.002515 seconds |

## 💻 Technologies Used

- Python
- TensorFlow / Keras
- OpenCV
- NumPy
- Matplotlib
- Pillow (PIL)
- Streamlit

## 🌐 Web Application

The project is deployed using Streamlit Community Cloud.

The application contains four main pages:

- **Home:** Project introduction and overview.
- **Image Processing:** Image upload, preview, image information and processing operations.
- **AI Classification:** AI classification project section.
- **Analytics:** Model performance and evaluation metrics.

### 🚀 Live Application

[Open Satellite AI – EuroSAT](https://satellite-ai-eurosat-ysv7ztf2abykgaz4wummqf.streamlit.app/)

## ⚙️ Running the Project Locally

1. Clone the repository:

   `git clone https://github.com/Zaiba512/satellite-ai-eurosat.git`

2. Navigate to the project folder:

   `cd satellite-ai-eurosat`

3. Install the required libraries:

   `pip install -r requirements.txt`

4. Run the Streamlit application:

   `streamlit run streamlit_app.py`

## 📁 Project Structure

```text
satellite-ai-eurosat/
│
├── streamlit_app.py
├── requirements.txt
└── README.md
```

## 👩‍💻 Developed By

**Noor Zaiba Ameen**

Satellite AI – EuroSAT Image Processing and Land-Cover Analysis

---

*This project was developed for academic purposes to demonstrate digital image processing, CNN-based satellite image classification and web application deployment.*
