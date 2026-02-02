# Smart OCR System - Tesseract OCR Edition with Baby Pink Theme
# Install: pip install pytesseract pillow gradio numpy opencv-python
# Download Tesseract: https://github.com/UB-Mannheim/tesseract/wiki

import gradio as gr
import pytesseract
import cv2
import numpy as np
from PIL import Image
import sys
import socket
import os

class SmartOCR:
    def __init__(self):
        # Configure Tesseract path (Windows)
        # If installed in default location, this should work
        # Otherwise, update the path to your Tesseract installation
        try:
            # Try default Windows installation path
            pytesseract.pytesseract.pytesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
            
            # Test if Tesseract is available
            test = pytesseract.get_tesseract_version()
            print(f"✓ Tesseract OCR loaded successfully! Version: {test}")
        except Exception as e:
            print(f"⚠ Tesseract not found at default location")
            print(f"Please download from: https://github.com/UB-Mannheim/tesseract/wiki")
            print(f"Or update the path in the script to your installation location")
            print(f"Error: {e}")
            sys.exit(1)
    
    def preprocess_image(self, image):
        """Enhance image quality for better OCR"""
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(gray)
        
        # Increase contrast using CLAHE
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(denoised)
        
        # Apply bilateral filter for edge preservation
        bilateral = cv2.bilateralFilter(enhanced, 9, 75, 75)
        
        # Apply thresholding
        _, thresh = cv2.threshold(bilateral, 150, 255, cv2.THRESH_BINARY)
        
        return thresh
    
    def extract_text_tesseract(self, image):
        """Extract text using Tesseract OCR"""
        try:
            # Tesseract configuration
            custom_config = r'--oem 3 --psm 6'
            
            # Extract text
            text = pytesseract.image_to_string(image, config=custom_config)
            
            # Get detailed info (optional)
            data = pytesseract.image_to_data(image, config=custom_config, output_type=pytesseract.Output.DICT)
            
            # Calculate confidence (average of detected confidences)
            confidences = [int(conf) for conf in data['confidence'] if int(conf) > 0]
            avg_confidence = np.mean(confidences) if confidences else 0
            
            return text, avg_confidence
        except Exception as e:
            print(f"OCR Error: {e}")
            return "", 0
    
    def process_image(self, image):
        """Main processing function"""
        if image is None:
            return "Please upload an image", 0
        
        try:
            # Convert PIL to OpenCV format
            img_array = np.array(image)
            img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
            
            # Preprocess
            processed = self.preprocess_image(img_cv)
            
            # Extract text using Tesseract
            text, confidence = self.extract_text_tesseract(processed)
            
            if not text or text.strip() == "":
                return "No text detected in image", 0
            
            return text, round(confidence, 2)
            
        except Exception as e:
            return f"Error processing image: {str(e)}", 0

def find_available_port(start_port=7860, max_port=7900):
    """Find an available port starting from start_port"""
    for port in range(start_port, max_port):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('127.0.0.1', port))
                return port
        except OSError:
            continue
    return None

# Initialize OCR
print("\n" + "="*60)
print("Initializing Smart OCR System with Tesseract...")
print("="*60)
ocr = SmartOCR()

# Find available port
available_port = find_available_port()
if available_port is None:
    print("Error: Could not find an available port between 7860-7900")
    sys.exit(1)

print(f"✓ Using port: {available_port}")

# Create custom theme with baby pink
custom_theme = gr.themes.Base(
    primary_hue="pink",
    secondary_hue="pink",
    neutral_hue="slate",
).set(
    # Baby pink colors
    body_background_fill="#FFF5F7",
    body_text_color="#2D1B1E",
    block_background_fill="#FFEBF0",
    block_border_color="#FFD6E8",
    block_shadow="0 4px 15px rgba(255, 182, 222, 0.15)",
    input_background_fill="#FFFFFF",
    input_border_color="#FFD6E8",
    button_primary_background_fill="#FF69B4",
    button_primary_background_fill_hover="#FF1493",
    button_primary_text_color="#FFFFFF",
    button_secondary_background_fill="#FFB6D9",
    button_secondary_background_fill_hover="#FF92C6",
    button_secondary_text_color="#FFFFFF",
)

# Create Gradio interface
def process_wrapper(image):
    text, conf = ocr.process_image(image)
    confidence_str = f"Confidence: {conf}%"
    return text, confidence_str

# Build UI with custom styling
css = """
/* Baby Pink Theme Customization */
.gradio-container {
    background: linear-gradient(135deg, #FFF5F7 0%, #FFE8F0 100%);
}

/* Bold topic heading */
.title-section {
    background: linear-gradient(135deg, #FF69B4 0%, #FF1493 100%);
    color: white;
    padding: 40px 30px;
    border-radius: 20px;
    margin-bottom: 30px;
    box-shadow: 0 8px 25px rgba(255, 105, 180, 0.25);
}

.title-section h1 {
    font-size: 3em;
    font-weight: 900;
    margin: 0;
    letter-spacing: -1px;
    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
}

.title-section p {
    font-size: 1.2em;
    margin: 15px 0 0 0;
    opacity: 0.95;
    font-weight: 500;
}

/* Card styling */
.upload-card {
    background: white;
    border: 2px solid #FFD6E8;
    border-radius: 15px;
    padding: 25px;
    box-shadow: 0 4px 15px rgba(255, 182, 222, 0.1);
}

/* Button styling */
.primary-btn {
    background: linear-gradient(135deg, #FF69B4 0%, #FF1493 100%) !important;
    border: none !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 1.1em !important;
    padding: 15px 40px !important;
    border-radius: 12px !important;
    box-shadow: 0 4px 15px rgba(255, 105, 180, 0.3) !important;
    transition: all 0.3s ease !important;
}

.primary-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(255, 105, 180, 0.4) !important;
}

/* Label styling */
.form-label {
    color: #FF69B4;
    font-weight: 700;
    font-size: 1.05em;
}

/* Output boxes */
.output-box {
    background: white;
    border: 2px solid #FFD6E8;
    border-radius: 12px;
    padding: 20px;
}

/* Tips section */
.tips-section {
    background: linear-gradient(135deg, #FFF0F5 0%, #FFE8F0 100%);
    border-left: 5px solid #FF69B4;
    padding: 20px;
    border-radius: 10px;
    margin-top: 30px;
}

.tips-section h3 {
    color: #FF1493;
    font-weight: 800;
    margin-top: 0;
}

.tips-section ul {
    color: #2D1B1E;
}

.tips-section li {
    margin: 8px 0;
    font-weight: 500;
}

/* Image upload area */
.image-upload {
    border: 3px dashed #FFD6E8 !important;
    border-radius: 15px !important;
    background: linear-gradient(135deg, #FFFBFC 0%, #FFF5F7 100%) !important;
}

/* Text output area */
.text-output {
    background: white !important;
    border: 2px solid #FFD6E8 !important;
    border-radius: 12px !important;
}

/* Confidence display */
.confidence-display {
    background: linear-gradient(135deg, #FFE8F0 0%, #FFF0F5 100%);
    border: 2px solid #FFD6E8;
    border-radius: 10px;
    padding: 15px;
}
"""

with gr.Blocks(theme=custom_theme, css=css, title="Smart OCR System") as demo:
    # Custom title section
    gr.HTML("""
    <div class="title-section">
        <h1>📄 Smart OCR System</h1>
        <p>Extract text from documents with precision and style - Powered by Tesseract OCR</p>
    </div>
    """)
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("### 📤 Upload Your Document")
            image_input = gr.Image(
                type="pil", 
                label="Document Image",
                elem_classes="image-upload"
            )
            process_btn = gr.Button(
                "🚀 Extract Text", 
                elem_classes="primary-btn",
                size="lg"
            )
            
        with gr.Column():
            gr.Markdown("### 📝 Extracted Content")
            text_output = gr.Textbox(
                label="Text Results",
                lines=15,
                placeholder="Your extracted text will appear here...",
                interactive=False,
                elem_classes="text-output"
            )
            confidence_output = gr.Textbox(
                label="📊 Accuracy Score",
                lines=1,
                interactive=False,
                elem_classes="confidence-display"
            )
    
    # Tips section
    gr.HTML("""
    <div class="tips-section">
        <h3>💡 Pro Tips for Best Results</h3>
        <ul>
            <li><strong>Lighting:</strong> Use well-lit images with minimal shadows and glare</li>
            <li><strong>Resolution:</strong> Higher resolution images (300+ DPI) produce better results</li>
            <li><strong>Format:</strong> Supports JPG, PNG, WebP, BMP, and other common formats</li>
            <li><strong>Text Type:</strong> Works best with printed text (books, documents, forms, receipts)</li>
            <li><strong>Angle:</strong> Keep documents straight and parallel to camera</li>
            <li><strong>Contrast:</strong> Good contrast between text and background improves accuracy</li>
        </ul>
    </div>
    """)
    
    # Connect button to processing function
    process_btn.click(
        fn=process_wrapper,
        inputs=image_input,
        outputs=[text_output, confidence_output]
    )

# Launch app
if __name__ == "__main__":
    print("\n" + "="*60)
    print("🌐 Starting Smart OCR Web Interface...")
    print("="*60)
    print(f"\n✓ Tesseract OCR Engine Enabled 🎯")
    print(f"✓ Baby Pink Theme Enabled 💗")
    print(f"✓ Open your browser to: http://localhost:{available_port}")
    print(f"✓ Or: http://127.0.0.1:{available_port}")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        demo.launch(
            server_name="127.0.0.1",
            server_port=available_port,
            share=False,
            show_error=True
        )
    except KeyboardInterrupt:
        print("\n\n✓ Server stopped.")
    except Exception as e:
        print(f"\n✗ Error: {e}")