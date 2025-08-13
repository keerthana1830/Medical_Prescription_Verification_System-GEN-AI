#!/usr/bin/env python3
"""
Tesseract OCR Installation Helper
"""

import os
import sys
import subprocess
import platform

def check_tesseract():
    """Check if Tesseract is installed and working"""
    try:
        result = subprocess.run(['tesseract', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ Tesseract is installed!")
            print(f"Version: {result.stdout.strip()}")
            return True
        else:
            print("❌ Tesseract is installed but not working properly")
            return False
    except FileNotFoundError:
        print("❌ Tesseract is not installed")
        return False
    except Exception as e:
        print(f"❌ Error checking Tesseract: {e}")
        return False

def install_tesseract_windows():
    """Install Tesseract on Windows"""
    print("🪟 Installing Tesseract on Windows...")
    print("\n📥 Download and install Tesseract:")
    print("1. Go to: https://github.com/UB-Mannheim/tesseract/wiki")
    print("2. Download the latest installer (e.g., tesseract-ocr-w64-setup-5.3.1.20230401.exe)")
    print("3. Run the installer")
    print("4. Add Tesseract to PATH environment variable")
    print("5. Restart your terminal/command prompt")
    
    # Check if it's in PATH after installation
    print("\n🔍 After installation, run this script again to verify")

def install_tesseract_macos():
    """Install Tesseract on macOS"""
    print("🍎 Installing Tesseract on macOS...")
    
    try:
        # Try using Homebrew
        result = subprocess.run(['brew', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("📦 Using Homebrew to install Tesseract...")
            subprocess.run(['brew', 'install', 'tesseract'], check=True)
            print("✅ Tesseract installed via Homebrew!")
            return True
        else:
            print("❌ Homebrew not found. Please install Homebrew first:")
            print("   /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"")
            return False
    except Exception as e:
        print(f"❌ Error installing via Homebrew: {e}")
        return False

def install_tesseract_linux():
    """Install Tesseract on Linux"""
    print("🐧 Installing Tesseract on Linux...")
    
    try:
        # Try different package managers
        package_managers = [
            ['apt-get', 'update', '&&', 'apt-get', 'install', '-y', 'tesseract-ocr'],
            ['yum', 'install', '-y', 'tesseract'],
            ['dnf', 'install', '-y', 'tesseract'],
            ['pacman', '-S', 'tesseract']
        ]
        
        for manager in package_managers:
            try:
                if manager[0] == 'apt-get':
                    # Split the command for apt-get
                    subprocess.run(['apt-get', 'update'], check=True)
                    subprocess.run(['apt-get', 'install', '-y', 'tesseract-ocr'], check=True)
                    print("✅ Tesseract installed via apt-get!")
                    return True
                else:
                    subprocess.run(manager, check=True)
                    print(f"✅ Tesseract installed via {manager[0]}!")
                    return True
            except:
                continue
        
        print("❌ Could not install Tesseract. Please install manually:")
        print("   Ubuntu/Debian: sudo apt-get install tesseract-ocr")
        print("   CentOS/RHEL: sudo yum install tesseract")
        print("   Arch: sudo pacman -S tesseract")
        return False
        
    except Exception as e:
        print(f"❌ Error installing Tesseract: {e}")
        return False

def install_language_packs():
    """Install additional language packs for better OCR"""
    print("\n🌍 Installing language packs...")
    
    system = platform.system().lower()
    
    if system == "windows":
        print("📥 Download additional language packs from:")
        print("   https://github.com/tesseract-ocr/tessdata")
        print("   Place .traineddata files in: C:\\Program Files\\Tesseract-OCR\\tessdata")
    
    elif system == "darwin":  # macOS
        try:
            subprocess.run(['brew', 'install', 'tesseract-lang'], check=True)
            print("✅ Language packs installed!")
        except:
            print("⚠️ Could not install language packs automatically")
    
    elif system == "linux":
        try:
            # Try to install language packs
            subprocess.run(['apt-get', 'install', '-y', 'tesseract-ocr-eng'], check=True)
            print("✅ English language pack installed!")
        except:
            print("⚠️ Could not install language packs automatically")

def test_ocr_functionality():
    """Test if OCR is working properly"""
    print("\n🧪 Testing OCR functionality...")
    
    try:
        # Create a simple test image
        from PIL import Image, ImageDraw, ImageFont
        
        # Create test image
        img = Image.new('RGB', (400, 200), color='white')
        draw = ImageDraw.Draw(img)
        
        # Try to use a font
        try:
            font = ImageFont.truetype("arial.ttf", 20)
        except:
            font = ImageFont.load_default()
        
        # Add test text
        draw.text((50, 50), "Test OCR Text", fill='black', font=font)
        draw.text((50, 100), "Amoxicillin 500mg", fill='black', font=font)
        
        # Save test image
        test_image = "ocr_test.png"
        img.save(test_image)
        print(f"📸 Created test image: {test_image}")
        
        # Test OCR
        import pytesseract
        text = pytesseract.image_to_string(img)
        
        if text.strip():
            print("✅ OCR is working!")
            print(f"Extracted text: {text.strip()}")
            return True
        else:
            print("❌ OCR extracted no text")
            return False
            
    except Exception as e:
        print(f"❌ OCR test failed: {e}")
        return False

def main():
    """Main installation function"""
    print("🔧 Tesseract OCR Installation Helper")
    print("=" * 50)
    
    # Check current status
    if check_tesseract():
        print("\n🎉 Tesseract is already installed and working!")
        install_language_packs()
        test_ocr_functionality()
        return
    
    # Install based on platform
    system = platform.system().lower()
    
    if system == "windows":
        install_tesseract_windows()
    elif system == "darwin":
        install_tesseract_macos()
    elif system == "linux":
        install_tesseract_linux()
    else:
        print(f"❌ Unsupported operating system: {system}")
        return
    
    # Verify installation
    print("\n🔍 Verifying installation...")
    if check_tesseract():
        install_language_packs()
        test_ocr_functionality()
        print("\n🎉 Tesseract installation completed!")
        print("\n💡 If you still have issues:")
        print("1. Restart your terminal/command prompt")
        print("2. Make sure Tesseract is in your PATH")
        print("3. Try running: tesseract --version")
    else:
        print("\n❌ Installation failed. Please try manual installation.")

if __name__ == "__main__":
    main()
