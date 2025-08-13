#!/usr/bin/env python3
"""
Simple backend test script
"""

import requests
import time

def test_backend():
    """Test if backend is responding"""
    print("🧪 Testing Backend Connection")
    print("=" * 40)
    
    try:
        # Test health endpoint
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend is running!")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ Backend responded with status: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend")
        print("   Make sure backend is running: python start_backend.py")
        return False
    except Exception as e:
        print(f"❌ Error testing backend: {e}")
        return False

def test_prescription_api():
    """Test prescription verification API"""
    print("\n💊 Testing Prescription API")
    print("=" * 40)
    
    test_text = "Amoxicillin 500mg - Take twice daily"
    
    try:
        response = requests.post(
            "http://localhost:8000/verify_prescription",
            json={"text": test_text},
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Prescription verification successful!")
            print(f"   Medicines found: {result.get('processing_summary', {}).get('medicines_found', 0)}")
            print(f"   Interactions found: {result.get('processing_summary', {}).get('interactions_found', 0)}")
            return True
        else:
            print(f"❌ API error: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing API: {e}")
        return False

def main():
    """Main test function"""
    print("🏥 Backend Connection Test")
    print("=" * 50)
    
    # Wait a bit for backend to be ready
    print("⏳ Waiting for backend to be ready...")
    time.sleep(2)
    
    # Test backend connection
    if not test_backend():
        print("\n❌ Backend test failed!")
        print("💡 Start the backend with: python start_backend.py")
        return
    
    # Test prescription API
    if not test_prescription_api():
        print("\n❌ API test failed!")
        return
    
    print("\n🎉 All tests passed!")
    print("✅ Backend is working correctly")
    print("\n💡 You can now:")
    print("   1. Start the frontend: python start_frontend.py")
    print("   2. Open http://localhost:8501 in your browser")
    print("   3. Test the complete system")

if __name__ == "__main__":
    main()
