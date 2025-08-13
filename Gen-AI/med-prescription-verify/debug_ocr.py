#!/usr/bin/env python3
"""
Debug script for OCR functionality
"""

import cv2
import numpy as np
from PIL import Image
import pytesseract
import os

def test_ocr_on_image(image_path):
    """Test OCR on a specific image with different preprocessing methods"""
    print(f"🧪 Testing OCR on: {image_path}")
    
    if not os.path.exists(image_path):
        print(f"❌ Image file not found: {image_path}")
        return
    
    # Load image
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("❌ Failed to load image with OpenCV")
            return
        
        print(f"📸 Image loaded: {image.shape}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Test different preprocessing methods
        methods = [
            ("Original", gray),
            ("Binary Threshold", cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]),
            ("Adaptive Threshold", cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)),
            ("Denoised", cv2.medianBlur(gray, 3)),
            ("Enhanced", cv2.filter2D(gray, -1, np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]]))),
            ("Morphology", cv2.morphologyEx(gray, cv2.MORPH_CLOSE, np.ones((2,2), np.uint8))),
        ]
        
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
        
        for method_name, processed_img in methods:
            print(f"\n🔍 Testing method: {method_name}")
            
            for config in configs:
                try:
                    # Convert to PIL for pytesseract
                    pil_img = Image.fromarray(processed_img)
                    
                    # Extract text
                    text = pytesseract.image_to_string(pil_img, config=config)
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
        
        # Save processed images for inspection
        output_dir = "debug_output"
        os.makedirs(output_dir, exist_ok=True)
        
        for i, (method_name, processed_img) in enumerate(methods):
            output_path = os.path.join(output_dir, f"{method_name.lower().replace(' ', '_')}.png")
            cv2.imwrite(output_path, processed_img)
            print(f"  Saved {method_name} to: {output_path}")
        
        return best_result
        
    except Exception as e:
        print(f"❌ Error processing image: {e}")
        return None

def create_test_image():
    """Create a simple test image with text for debugging"""
    print("🎨 Creating test image...")
    
    # Create a white image
    img = np.ones((400, 600, 3), dtype=np.uint8) * 255
    
    # Add some text
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(img, "Amoxicillin 500mg", (50, 100), font, 1, (0, 0, 0), 2)
    cv2.putText(img, "Take twice daily", (50, 150), font, 0.8, (0, 0, 0), 2)
    cv2.putText(img, "Ibuprofen 400mg", (50, 200), font, 1, (0, 0, 0), 2)
    cv2.putText(img, "As needed for pain", (50, 250), font, 0.8, (0, 0, 0), 2)
    cv2.putText(img, "Paracetamol 1000mg", (50, 300), font, 1, (0, 0, 0), 2)
    cv2.putText(img, "Every 6 hours", (50, 350), font, 0.8, (0, 0, 0), 2)
    
    # Save test image
    test_image_path = "test_prescription.png"
    cv2.imwrite(test_image_path, img)
    print(f"✅ Test image created: {test_image_path}")
    
    return test_image_path

def main():
    """Main function"""
    print("🚀 OCR Debug Tool for Medicine Prescription Verification\n")
    
    # Check if test image exists, create if not
    test_image = "test_prescription.png"
    if not os.path.exists(test_image):
        test_image = create_test_image()
    
    # Test OCR on the test image
    result = test_ocr_on_image(test_image)
    
    if result:
        print(f"\n🎉 OCR test completed successfully!")
        print(f"Extracted text length: {len(result)} characters")
    else:
        print(f"\n❌ OCR test failed!")

if __name__ == "__main__":
    main()
