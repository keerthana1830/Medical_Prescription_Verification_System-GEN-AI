#!/usr/bin/env python3
"""
Simple OCR Debug Tool (No OpenCV required)
"""

from PIL import Image, ImageDraw, ImageFont
import pytesseract
import os

def create_test_image():
    """Create a simple test image with text for debugging"""
    print("🎨 Creating test image...")
    
    # Create a white image
    img = Image.new('RGB', (600, 400), color='white')
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fallback to basic if not available
    try:
        # Try to use a system font
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 24)
        except:
            try:
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
            except:
                # Use default font
                font = ImageFont.load_default()
    
    # Add text
    text_lines = [
        "Amoxicillin 500mg",
        "Take twice daily",
        "Ibuprofen 400mg", 
        "As needed for pain",
        "Paracetamol 1000mg",
        "Every 6 hours"
    ]
    
    y_position = 50
    for line in text_lines:
        draw.text((50, y_position), line, fill='black', font=font)
        y_position += 40
    
    # Save test image
    test_image_path = "test_prescription.png"
    img.save(test_image_path)
    print(f"✅ Test image created: {test_image_path}")
    
    return test_image_path

def test_ocr_on_image(image_path):
    """Test OCR on a specific image with different configurations"""
    print(f"🧪 Testing OCR on: {image_path}")
    
    if not os.path.exists(image_path):
        print(f"❌ Image file not found: {image_path}")
        return
    
    # Load image
    try:
        image = Image.open(image_path)
        print(f"📸 Image loaded: {image.size}, mode: {image.mode}")
        
        # Convert to grayscale for better OCR
        if image.mode in ('RGBA', 'LA', 'P'):
            image = image.convert('L')
            print("🔄 Converted to grayscale")
        
        # Test different OCR configurations
        configs = [
            '--oem 3 --psm 6',   # Default
            '--oem 3 --psm 8',   # Single word
            '--oem 3 --psm 13',  # Raw line
            '--oem 1 --psm 6',   # Legacy engine
            '--oem 3 --psm 3',   # Fully automatic
        ]
        
        best_result = ""
        best_score = 0
        
        for config in configs:
            try:
                # Extract text
                text = pytesseract.image_to_string(image, config=config)
                text = text.strip()
                
                if text:
                    # Score based on length and content quality
                    score = len(text)
                    if any(word in text.lower() for word in ['mg', 'tablet', 'daily', 'twice']):
                        score += 100  # Bonus for medical terms
                    
                    print(f"  Config {config}: {len(text)} chars, score: {score}")
                    print(f"  Preview: {text[:100]}...")
                    
                    if score > best_score:
                        best_score = score
                        best_result = text
                        
            except Exception as e:
                print(f"  Config {config} failed: {e}")
                continue
        
        print(f"\n🏆 Best OCR result (score: {best_score}):")
        print(f"Text: {best_result}")
        
        return best_result
        
    except Exception as e:
        print(f"❌ Error processing image: {e}")
        return None

def main():
    """Main function"""
    print("🚀 Simple OCR Debug Tool for Medicine Prescription Verification\n")
    
    # Check if test image exists, create if not
    test_image = "test_prescription.png"
    if not os.path.exists(test_image):
        test_image = create_test_image()
    
    # Test OCR on the test image
    result = test_ocr_on_image(test_image)
    
    if result:
        print(f"\n🎉 OCR test completed successfully!")
        print(f"Extracted text length: {len(result)} characters")
        
        # Test medicine extraction
        print("\n🔍 Testing medicine extraction...")
        from backend.nlp_utils import extract_drug_info
        drugs = extract_drug_info(result)
        if drugs:
            print(f"✅ Found {len(drugs)} medicines:")
            for drug in drugs:
                print(f"  - {drug['text']}: {drug.get('dosage', 'No dosage')}")
        else:
            print("❌ No medicines detected")
    else:
        print(f"\n❌ OCR test failed!")

if __name__ == "__main__":
    main()
