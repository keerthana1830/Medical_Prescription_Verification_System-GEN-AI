#!/usr/bin/env python3
"""
Comprehensive OCR Diagnostic Tool
"""

import os
import sys
import platform
from PIL import Image, ImageDraw, ImageFont
import subprocess

def check_system_info():
    """Check system information"""
    print("🖥️ System Information")
    print("=" * 40)
    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Python: {sys.version}")
    print(f"Architecture: {platform.machine()}")
    print()

def check_tesseract_installation():
    """Check Tesseract installation"""
    print("🔍 Tesseract Installation Check")
    print("=" * 40)
    
    # Check if tesseract command exists
    try:
        result = subprocess.run(['tesseract', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ Tesseract command found")
            print(f"Version: {result.stdout.strip()}")
            return True
        else:
            print("❌ Tesseract command failed")
            print(f"Error: {result.stderr}")
            return False
    except FileNotFoundError:
        print("❌ Tesseract command not found in PATH")
        return False
    except Exception as e:
        print(f"❌ Error checking Tesseract: {e}")
        return False

def check_python_packages():
    """Check required Python packages"""
    print("\n📦 Python Package Check")
    print("=" * 40)
    
    required_packages = [
        'pytesseract',
        'PIL',
        'transformers',
        'torch'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'PIL':
                import PIL
                print(f"✅ {package}: {PIL.__version__}")
            elif package == 'pytesseract':
                import pytesseract
                print(f"✅ {package}: {pytesseract.__version__}")
            elif package == 'transformers':
                import transformers
                print(f"✅ {package}: {transformers.__version__}")
            elif package == 'torch':
                import torch
                print(f"✅ {package}: {torch.__version__}")
        except ImportError:
            print(f"❌ {package}: Not installed")
            missing_packages.append(package)
        except Exception as e:
            print(f"⚠️ {package}: Error checking version - {e}")
    
    if missing_packages:
        print(f"\n📥 Install missing packages:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    
    return True

def check_tesseract_path():
    """Check Tesseract path configuration"""
    print("\n🗂️ Tesseract Path Check")
    print("=" * 40)
    
    try:
        import pytesseract
        
        # Check if pytesseract can find tesseract
        try:
            version = pytesseract.get_tesseract_version()
            print(f"✅ pytesseract found Tesseract: {version}")
            return True
        except Exception as e:
            print(f"❌ pytesseract cannot find Tesseract: {e}")
            
            # Try to set path manually
            system = platform.system().lower()
            if system == "windows":
                possible_paths = [
                    r"C:\Program Files\Tesseract-OCR\tesseract.exe",
                    r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
                ]
            elif system == "darwin":  # macOS
                possible_paths = [
                    "/usr/local/bin/tesseract",
                    "/opt/homebrew/bin/tesseract"
                ]
            else:  # Linux
                possible_paths = [
                    "/usr/bin/tesseract",
                    "/usr/local/bin/tesseract"
                ]
            
            print("🔍 Checking common Tesseract paths:")
            for path in possible_paths:
                if os.path.exists(path):
                    print(f"  ✅ Found: {path}")
                    try:
                        pytesseract.pytesseract.tesseract_cmd = path
                        version = pytesseract.get_tesseract_version()
                        print(f"  🎉 Successfully configured: {version}")
                        return True
                    except Exception as e:
                        print(f"  ❌ Failed to use: {e}")
                else:
                    print(f"  ❌ Not found: {path}")
            
            return False
            
    except Exception as e:
        print(f"❌ Error checking Tesseract path: {e}")
        return False

def create_test_images():
    """Create various test images for OCR testing"""
    print("\n🎨 Creating Test Images")
    print("=" * 40)
    
    test_images = []
    
    # Test 1: Simple black text on white
    img1 = Image.new('RGB', (600, 400), color='white')
    draw1 = ImageDraw.Draw(img1)
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    draw1.text((50, 50), "Amoxicillin 500mg", fill='black', font=font)
    draw1.text((50, 100), "Take twice daily", fill='black', font=font)
    draw1.text((50, 150), "Ibuprofen 400mg", fill='black', font=font)
    
    img1.save("test_simple.png")
    test_images.append("test_simple.png")
    print("✅ Created: test_simple.png")
    
    # Test 2: High contrast
    img2 = Image.new('RGB', (600, 400), color='white')
    draw2 = ImageDraw.Draw(img2)
    draw2.text((50, 50), "PARACETAMOL 1000mg", fill='black', font=font)
    draw2.text((50, 100), "Every 6 hours", fill='black', font=font)
    
    img2.save("test_contrast.png")
    test_images.append("test_contrast.png")
    print("✅ Created: test_contrast.png")
    
    # Test 3: Small text
    img3 = Image.new('RGB', (600, 400), color='white')
    draw3 = ImageDraw.Draw(img3)
    try:
        small_font = ImageFont.truetype("arial.ttf", 16)
    except:
        small_font = ImageFont.load_default()
    
    draw3.text((50, 50), "Simvastatin 20mg", fill='black', font=small_font)
    draw3.text((50, 100), "Atorvastatin 10mg", fill='black', font=small_font)
    
    img3.save("test_small.png")
    test_images.append("test_small.png")
    print("✅ Created: test_small.png")
    
    return test_images

def test_ocr_on_images(image_paths):
    """Test OCR on multiple test images"""
    print("\n🧪 OCR Testing on Test Images")
    print("=" * 40)
    
    try:
        import pytesseract
        
        for image_path in image_paths:
            print(f"\n🔍 Testing: {image_path}")
            
            if not os.path.exists(image_path):
                print(f"  ❌ Image not found: {image_path}")
                continue
            
            try:
                image = Image.open(image_path)
                print(f"  📸 Image: {image.size}, {image.mode}")
                
                # Test different OCR configurations
                configs = [
                    '--oem 3 --psm 6',   # Default
                    '--oem 3 --psm 8',   # Single word
                    '--oem 3 --psm 13',  # Raw line
                ]
                
                best_result = ""
                best_score = 0
                
                for config in configs:
                    try:
                        text = pytesseract.image_to_string(image, config=config)
                        text = text.strip()
                        
                        if text:
                            score = len(text)
                            # Bonus for medical terms
                            if any(term in text.lower() for term in ['mg', 'daily', 'hour']):
                                score += 50
                            
                            print(f"    Config {config}: {len(text)} chars, score: {score}")
                            
                            if score > best_score:
                                best_score = score
                                best_result = text
                        else:
                            print(f"    Config {config}: No text extracted")
                            
                    except Exception as e:
                        print(f"    Config {config}: Failed - {e}")
                
                if best_result:
                    print(f"  ✅ Best result: {len(best_result)} chars")
                    print(f"     Text: {best_result[:100]}...")
                else:
                    print(f"  ❌ No text extracted from any config")
                    
            except Exception as e:
                print(f"  ❌ Error processing image: {e}")
                
    except ImportError:
        print("❌ pytesseract not available")
        return False
    
    return True

def provide_solutions():
    """Provide solutions for common OCR issues"""
    print("\n💡 Solutions for Common OCR Issues")
    print("=" * 40)
    
    system = platform.system().lower()
    
    print("1. **Tesseract Not Installed:**")
    if system == "windows":
        print("   - Download from: https://github.com/UB-Mannheim/tesseract/wiki")
        print("   - Install and add to PATH environment variable")
    elif system == "darwin":
        print("   - Install Homebrew: /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"")
        print("   - Run: brew install tesseract")
    else:
        print("   - Ubuntu/Debian: sudo apt-get install tesseract-ocr")
        print("   - CentOS/RHEL: sudo yum install tesseract")
    
    print("\n2. **Tesseract Not in PATH:**")
    print("   - Restart terminal after installation")
    print("   - Check PATH environment variable")
    print("   - Try: tesseract --version")
    
    print("\n3. **Poor OCR Results:**")
    print("   - Use high-resolution images (300+ DPI)")
    print("   - Ensure good contrast (black text on white background)")
    print("   - Avoid blurry or low-quality images")
    print("   - Use printed text instead of handwriting")
    
    print("\n4. **Python Package Issues:**")
    print("   - Install requirements: pip install -r requirements.txt")
    print("   - Upgrade packages: pip install --upgrade pytesseract pillow")
    
    print("\n5. **Test OCR Functionality:**")
    print("   - Run: python debug_ocr_simple.py")
    print("   - Check terminal output for error messages")

def main():
    """Main diagnostic function"""
    print("🔧 OCR Diagnostic Tool")
    print("=" * 50)
    
    # Check system
    check_system_info()
    
    # Check packages
    packages_ok = check_python_packages()
    
    # Check Tesseract installation
    tesseract_installed = check_tesseract_installation()
    
    # Check Tesseract path
    tesseract_path_ok = check_tesseract_path()
    
    # Create test images
    test_images = create_test_images()
    
    # Test OCR
    ocr_working = test_ocr_on_images(test_images)
    
    # Summary
    print("\n📊 Diagnostic Summary")
    print("=" * 40)
    print(f"Python packages: {'✅' if packages_ok else '❌'}")
    print(f"Tesseract installed: {'✅' if tesseract_installed else '❌'}")
    print(f"Tesseract path: {'✅' if tesseract_path_ok else '❌'}")
    print(f"OCR working: {'✅' if ocr_working else '❌'}")
    
    if not all([packages_ok, tesseract_installed, tesseract_path_ok, ocr_working]):
        print("\n❌ Issues detected. See solutions below:")
        provide_solutions()
    else:
        print("\n🎉 All checks passed! OCR should be working properly.")
        print("\n💡 If you still have issues with prescription images:")
        print("   - Try different image formats (PNG, JPG)")
        print("   - Ensure good image quality")
        print("   - Use the text input mode as backup")

if __name__ == "__main__":
    main()
