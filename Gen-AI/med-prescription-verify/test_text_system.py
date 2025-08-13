#!/usr/bin/env python3
"""
Test script for text-only prescription verification system
"""

import requests
import json
import time

def test_backend_api():
    """Test the backend API endpoints"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing Backend API")
    print("=" * 40)
    
    # Test health check
    try:
        response = requests.get(f"{base_url}/health", timeout=10)
        if response.status_code == 200:
            print("✅ Health check: PASSED")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health check: FAILED - Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check: FAILED - Error: {e}")
        return False
    
    # Test root endpoint
    try:
        response = requests.get(f"{base_url}/", timeout=10)
        if response.status_code == 200:
            print("✅ Root endpoint: PASSED")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Root endpoint: FAILED - Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Root endpoint: FAILED - Error: {e}")
        return False
    
    return True

def test_prescription_verification():
    """Test prescription verification with sample text"""
    base_url = "http://localhost:8000"
    
    print("\n💊 Testing Prescription Verification")
    print("=" * 40)
    
    # Sample prescription text
    test_prescriptions = [
        {
            "name": "Simple prescription",
            "text": "Amoxicillin 500mg - Take twice daily"
        },
        {
            "name": "Multiple medicines",
            "text": "Ibuprofen 400mg - Take every 6 hours\nParacetamol 1000mg - Take as needed"
        },
        {
            "name": "Complex prescription",
            "text": "Simvastatin 20mg - Take once daily\nMetformin 500mg - Take twice daily with meals\nAspirin 100mg - Take once daily"
        }
    ]
    
    for test in test_prescriptions:
        print(f"\n🔍 Testing: {test['name']}")
        print(f"   Text: {test['text']}")
        
        try:
            response = requests.post(
                f"{base_url}/verify_prescription",
                json={"text": test['text']},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print("   ✅ Verification: PASSED")
                print(f"   📊 Medicines found: {result.get('processing_summary', {}).get('medicines_found', 0)}")
                print(f"   ⚠️  Interactions: {result.get('processing_summary', {}).get('interactions_found', 0)}")
                
                # Show extracted medicines
                if 'medicines' in result and result['medicines']:
                    print("   💊 Extracted medicines:")
                    for med in result['medicines']:
                        print(f"      - {med['name']} ({med['dosage']})")
                
            else:
                print(f"   ❌ Verification: FAILED - Status: {response.status_code}")
                print(f"      Error: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Verification: FAILED - Error: {e}")

def test_error_handling():
    """Test error handling with invalid inputs"""
    base_url = "http://localhost:8000"
    
    print("\n🚨 Testing Error Handling")
    print("=" * 40)
    
    # Test empty text
    try:
        response = requests.post(
            f"{base_url}/verify_prescription",
            json={"text": ""},
            timeout=10
        )
        
        if response.status_code == 400:
            print("✅ Empty text handling: PASSED")
        else:
            print(f"❌ Empty text handling: FAILED - Expected 400, got {response.status_code}")
            
    except Exception as e:
        print(f"❌ Empty text handling: FAILED - Error: {e}")
    
    # Test missing text field
    try:
        response = requests.post(
            f"{base_url}/verify_prescription",
            json={},
            timeout=10
        )
        
        if response.status_code == 422:  # Validation error
            print("✅ Missing text field handling: PASSED")
        else:
            print(f"❌ Missing text field handling: FAILED - Expected 422, got {response.status_code}")
            
    except Exception as e:
        print(f"❌ Missing text field handling: FAILED - Error: {e}")

def main():
    """Main test function"""
    print("🏥 Medicine Prescription Verification System - Text-Only Test")
    print("=" * 70)
    
    # Wait for backend to be ready
    print("⏳ Waiting for backend to be ready...")
    time.sleep(2)
    
    # Test backend API
    if not test_backend_api():
        print("\n❌ Backend API tests failed. Make sure the backend is running.")
        return
    
    # Test prescription verification
    test_prescription_verification()
    
    # Test error handling
    test_error_handling()
    
    print("\n🎉 All tests completed!")
    print("\n💡 To test the full system:")
    print("   1. Start the system: python start_system.py")
    print("   2. Open frontend: http://localhost:8501")
    print("   3. Try text input and PDF upload")

if __name__ == "__main__":
    main()
