# 🔍 OCR Troubleshooting Guide

## 🚨 **Why OCR (Text Extraction from Images) Fails**

### **1. Tesseract Not Installed (Most Common Issue)**

**Symptoms:**

- Error: `TesseractNotFoundError`
- Error: `No module named 'cv2'` (if using enhanced version)
- No text extracted from any image

**Solutions:**

```bash
# Run the diagnostic tool
python diagnose_ocr.py

# Install Tesseract helper
python install_tesseract.py
```

### **2. Tesseract Not in PATH**

**Symptoms:**

- Tesseract installed but `tesseract --version` fails
- pytesseract cannot find Tesseract

**Solutions:**

- **Windows**: Add `C:\Program Files\Tesseract-OCR\` to PATH
- **macOS**: `brew install tesseract` (automatically adds to PATH)
- **Linux**: `sudo apt-get install tesseract-ocr` (automatically adds to PATH)

### **3. Poor Image Quality**

**Symptoms:**

- Text extracted but incomplete or garbled
- No text extracted from low-resolution images

**Solutions:**

- Use images with **300+ DPI resolution**
- Ensure **good contrast** (black text on white background)
- **Avoid blurry, low-quality, or compressed images**
- Use **printed text** instead of handwriting

### **4. Python Package Issues**

**Symptoms:**

- Import errors
- Version compatibility issues

**Solutions:**

```bash
# Install all requirements
pip install -r requirements.txt

# Upgrade specific packages
pip install --upgrade pytesseract pillow
```

## 🛠️ **Step-by-Step Fix Process**

### **Step 1: Run Diagnostic Tool**

```bash
python diagnose_ocr.py
```

This will:

- ✅ Check system information
- ✅ Verify Python packages
- ✅ Test Tesseract installation
- ✅ Create test images
- ✅ Test OCR functionality
- ✅ Provide specific solutions

### **Step 2: Install Tesseract (if needed)**

```bash
python install_tesseract.py
```

**For Windows:**

1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run installer
3. Add to PATH environment variable
4. Restart terminal

**For macOS:**

```bash
brew install tesseract
```

**For Linux:**

```bash
sudo apt-get install tesseract-ocr
```

### **Step 3: Test OCR Functionality**

```bash
# Test with simple images
python debug_ocr_simple.py

# Test with enhanced features (requires OpenCV)
python debug_ocr.py
```

### **Step 4: Verify Installation**

```bash
# Check Tesseract version
tesseract --version

# Check Python can find Tesseract
python -c "import pytesseract; print(pytesseract.get_tesseract_version())"
```

## 📸 **Image Quality Requirements**

### **✅ Good Images (OCR Works Well)**

- **Resolution**: 300+ DPI
- **Format**: PNG, JPG, JPEG
- **Contrast**: Black text on white background
- **Text**: Printed, clear, horizontal
- **Size**: At least 200x200 pixels

### **❌ Poor Images (OCR Fails)**

- **Resolution**: Less than 150 DPI
- **Format**: Heavily compressed, low quality
- **Contrast**: Poor contrast, colored text
- **Text**: Handwritten, blurry, at angles
- **Size**: Very small or cropped

## 🔧 **Advanced Troubleshooting**

### **Manual Tesseract Path Setting**

If automatic detection fails:

```python
import pytesseract

# Windows
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# macOS
pytesseract.pytesseract.tesseract_cmd = '/usr/local/bin/tesseract'

# Linux
pytesseract.pytesseract.tesseract_cmd = '/usr/bin/tesseract'
```

### **Test Different OCR Configurations**

```python
import pytesseract
from PIL import Image

image = Image.open('your_image.png')

# Try different configurations
configs = [
    '--oem 3 --psm 6',   # Default
    '--oem 3 --psm 8',   # Single word
    '--oem 3 --psm 13',  # Raw line
    '--oem 1 --psm 6',   # Legacy engine
]

for config in configs:
    try:
        text = pytesseract.image_to_string(image, config=config)
        print(f"Config {config}: {text[:100]}...")
    except Exception as e:
        print(f"Config {config} failed: {e}")
```

### **Image Preprocessing**

```python
from PIL import Image, ImageEnhance, ImageFilter

# Load image
image = Image.open('your_image.png')

# Convert to grayscale
gray = image.convert('L')

# Enhance contrast
enhancer = ImageEnhance.Contrast(gray)
enhanced = enhancer.enhance(2.0)

# Sharpen
sharpened = enhanced.filter(ImageFilter.SHARPEN)

# Save processed image
sharpened.save('processed_image.png')
```

## 🧪 **Testing Your Setup**

### **Quick Test**

```bash
# Create test image and test OCR
python debug_ocr_simple.py
```

### **Comprehensive Test**

```bash
# Full system diagnostic
python diagnose_ocr.py
```

### **Manual Test**

```bash
# Test Tesseract directly
tesseract test_simple.png stdout

# Test Python integration
python -c "
from PIL import Image
import pytesseract
img = Image.open('test_simple.png')
text = pytesseract.image_to_string(img)
print('Extracted text:', text)
"
```

## 🆘 **Common Error Messages & Solutions**

### **Error: `TesseractNotFoundError`**

**Solution**: Install Tesseract OCR engine

```bash
python install_tesseract.py
```

### **Error: `No module named 'cv2'`**

**Solution**: Install OpenCV or use simple version

```bash
pip install opencv-python
# OR use the simple version that doesn't require OpenCV
```

### **Error: `tesseract is not recognized`**

**Solution**: Add Tesseract to PATH environment variable

### **Error: `Permission denied`**

**Solution**: Run with appropriate permissions

```bash
# Linux/macOS
sudo python install_tesseract.py

# Windows: Run as Administrator
```

### **Error: `No text extracted`**

**Solutions**:

1. Check image quality
2. Try different image formats
3. Use text input mode instead
4. Improve image contrast and resolution

## 📱 **Alternative Solutions**

### **If OCR Still Doesn't Work**

1. **Use Text Input Mode**: Type prescription details manually
2. **Improve Image Quality**: Take better photos with good lighting
3. **Use Scanner**: Scan prescriptions instead of taking photos
4. **Try Different Images**: Test with various image qualities

### **Backup Methods**

- **Manual Entry**: Type prescription text directly
- **Copy-Paste**: Copy text from digital prescriptions
- **Voice Input**: Use speech-to-text for prescriptions

## 🎯 **Success Checklist**

- ✅ Tesseract OCR engine installed
- ✅ Tesseract in PATH environment variable
- ✅ Python packages installed (`pytesseract`, `Pillow`)
- ✅ Test images work with OCR
- ✅ High-quality prescription images
- ✅ Good contrast and resolution
- ✅ Printed text (not handwritten)

## 📞 **Getting Help**

If you still have issues:

1. **Run the diagnostic tool**: `python diagnose_ocr.py`
2. **Check terminal error messages** for specific issues
3. **Verify Tesseract installation**: `tesseract --version`
4. **Test with simple images** first
5. **Use text input mode** as backup

---

**💡 Pro Tip**: Start with the diagnostic tool to identify the exact issue, then follow the specific solution provided.
