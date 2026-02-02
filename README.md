# 📄 Smart OCR System

A beautiful and powerful OCR (Optical Character Recognition) system with a stunning baby pink theme. Extract text from documents, images, receipts, forms, and more with high accuracy using three different OCR engines.

![Smart OCR System](pic1.png)

## ✨ Features

- **🎨 Beautiful Baby Pink UI**: Eye-catching gradient design with smooth animations
- **🎯 Multiple OCR Engines**: Three implementations for optimal accuracy
  - EasyOCR - Supports 80+ languages
  - Tesseract OCR - Industry-standard engine
  - PaddleOCR - Fast and highly accurate
- **📊 Confidence Scoring**: Get accuracy metrics for each extraction
- **🔄 Smart Image Preprocessing**: Automatic enhancement for better results
- **💻 User-Friendly Interface**: Simple drag-and-drop functionality
- **🌐 Web-Based**: Access through your browser, no installation needed

## 🚀 Why Three OCR Engines?

To maximize accuracy and reliability, this project includes three different OCR implementations:

1. **EasyOCR** (`Smart_OCR.py`)
   - Best for: Multi-language documents, handwritten text
   - Pros: 80+ language support, good with various fonts
   - Cons: Slower processing, larger model size

2. **Tesseract OCR** (`Smart_tesseractOCR.py`)
   - Best for: High-quality printed documents, forms, receipts
   - Pros: Industry standard, highly optimized, lightweight
   - Cons: Requires separate installation, less accurate with handwriting

3. **PaddleOCR** (`Smart_PaddleOCR.py`)
   - Best for: Fast processing, accurate results, mixed documents
   - Pros: Excellent speed-accuracy balance, angle correction
   - Cons: Slightly larger dependencies

**Recommendation**: Try all three to find which works best for your specific use case!

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🔧 Installation

### Option 1: EasyOCR (Recommended for Beginners)

```bash
# Install required packages
pip install easyocr opencv-python pillow gradio numpy

# Run the application
python Smart_OCR.py
```

### Option 2: Tesseract OCR

```bash
# 1. Install Tesseract OCR engine
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
# Default installation path: C:\Program Files\Tesseract-OCR\

# 2. Install Python packages
pip install pytesseract pillow gradio numpy opencv-python

# 3. Run the application
python Smart_tesseractOCR.py
```

### Option 3: PaddleOCR

```bash
# Install required packages
pip install paddleocr opencv-python pillow gradio numpy

# Run the application
python Smart_PaddleOCR.py
```

## 🎮 Usage

1. **Start the application**:
   ```bash
   python Smart_OCR.py
   # or
   python Smart_tesseractOCR.py
   # or
   python Smart_PaddleOCR.py
   ```

2. **Open your browser** to the URL shown in the terminal:
   - Usually: `http://localhost:7860`
   - Alternative: `http://127.0.0.1:7860`

3. **Upload an image**:
   - Click the upload area
   - Drag and drop or browse for your document

4. **Extract text**:
   - Click the "🚀 Extract Text" button
   - View results and confidence score

5. **Copy or save** the extracted text as needed

## 📸 Supported Image Formats

- ✅ JPG/JPEG
- ✅ PNG
- ✅ WebP
- ✅ BMP
- ✅ TIFF
- ✅ GIF

## 💡 Pro Tips for Best Results

### Lighting
- Use well-lit images with minimal shadows
- Avoid glare and reflections
- Natural daylight works best

### Image Quality
- Higher resolution (300+ DPI) is better
- Clear, sharp images produce best results
- Avoid blurry or out-of-focus images

### Document Positioning
- Keep documents straight and parallel to camera
- Avoid angles or skewed perspectives
- Fill the frame with the document

### Text Clarity
- Good contrast between text and background
- Clean, uncrumpled documents
- Remove any obstructions or markings

### Preprocessing
- All three versions include automatic image enhancement
- Grayscale conversion
- Noise reduction
- Contrast adjustment
- Adaptive thresholding

## 🛠️ Technical Details

### Image Preprocessing Pipeline

1. **Grayscale Conversion**: Simplifies processing
2. **Denoising**: Removes digital noise
3. **CLAHE**: Improves contrast adaptively
4. **Bilateral Filtering**: Preserves edges while smoothing
5. **Thresholding**: Separates text from background

### Confidence Scoring

Each OCR engine provides confidence metrics:
- **EasyOCR**: Average of detection confidences
- **Tesseract**: Word-level confidence averaging
- **PaddleOCR**: Line-level confidence scoring

Higher scores (closer to 100%) indicate more reliable results.

## 🎨 Theme Customization

The baby pink theme uses:
- Primary: `#FF69B4` (Hot Pink)
- Secondary: `#FF1493` (Deep Pink)
- Background: `#FFF5F7` (Light Pink)
- Borders: `#FFD6E8` (Pale Pink)

Want to customize? Edit the CSS section in the Python files!

## 📊 Comparison Table

| Feature | EasyOCR | Tesseract | PaddleOCR |
|---------|---------|-----------|-----------|
| **Languages** | 80+ | 100+ | 80+ |
| **Speed** | Medium | Fast | Very Fast |
| **Accuracy** | High | Very High | Very High |
| **Handwriting** | Good | Fair | Good |
| **Installation** | Easy | Moderate | Easy |
| **Size** | Large | Small | Medium |

## 🐛 Troubleshooting

### Port Already in Use
The application automatically finds an available port between 7860-7900.

### Tesseract Not Found
Make sure Tesseract is installed and the path in the script matches your installation:
```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

### Model Download Fails
On first run, models are downloaded automatically. Ensure you have:
- Stable internet connection
- Sufficient disk space (2-5 GB)
- No firewall blocking downloads

### Low Accuracy
Try:
- Using a higher resolution image
- Ensuring better lighting
- Trying a different OCR engine
- Preprocessing the image manually

## 📝 License

This project is open source and available for personal and educational use.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 💖 Acknowledgments

- **EasyOCR**: [JaidedAI](https://github.com/JaidedAI/EasyOCR)
- **Tesseract OCR**: [Google](https://github.com/tesseract-ocr/tesseract)
- **PaddleOCR**: [PaddlePaddle](https://github.com/PaddlePaddle/PaddleOCR)
- **Gradio**: For the amazing UI framework

## 📧 Support

If you encounter any issues or have questions, feel free to:
- Open an issue on GitHub
- Check the documentation links above
- Review the troubleshooting section

---

**Made with 💗 and Python**

*Enjoy extracting text with style!* ✨
