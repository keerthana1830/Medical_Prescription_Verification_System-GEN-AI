#!/usr/bin/env python3
"""
Test script for the medicine prescription verification system
"""

import requests
import json

def test_backend():
    """Test the backend API directly"""
    print("🧪 Testing Backend API...")
    
    # Test 1: Text input with common medicines
    test_data = {
        "age": 30,
        "text_input": "Amoxicillin 500mg twice daily, Ibuprofen 400mg as needed for pain"
    }
    
    try:
        response = requests.post(
            "http://localhost:8000/analyse_prescription/",
            data=test_data
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Backend test successful!")
            print(f"📊 Processing Summary: {result.get('processing_summary', 'N/A')}")
            print(f"💊 Medications found: {len(result.get('medications', []))}")
            print(f"⚠️ Interactions found: {len(result.get('interactions', []))}")
            print(f"👶 Dosage issues: {len(result.get('dosage_issues', []))}")
            print(f"💡 Alternatives suggested: {len(result.get('alternatives', []))}")
            
            # Show detailed results
            if result.get('medications'):
                print("\n📋 Medication Details:")
                for med in result['medications']:
                    print(f"  - {med['name']}: {med.get('dosage', 'No dosage')}")
                    if med.get('details'):
                        details = med['details']
                        print(f"    Dosage range: {details.get('dosage_range', 'N/A')}")
                        print(f"    Side effects: {details.get('side_effects', 'N/A')}")
            
            if result.get('interactions'):
                print("\n⚠️ Drug Interactions:")
                for interaction in result['interactions']:
                    drugs = " + ".join(interaction['drug_pair'])
                    print(f"  - {drugs}: {interaction['severity']} - {interaction['description']}")
            
            return True
        else:
            print(f"❌ Backend test failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend. Make sure it's running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

def test_medicine_extraction():
    """Test medicine name extraction"""
    print("\n🧪 Testing Medicine Extraction...")
    
    test_cases = [
        "Amoxicillin 500mg",
        "Ibuprofen 400mg",
        "Paracetamol 1000mg",
        "Aspirin 100mg",
        "Metformin 500mg"
    ]
    
    for test_case in test_cases:
        test_data = {
            "age": 25,
            "text_input": test_case
        }
        
        try:
            response = requests.post(
                "http://localhost:8000/analyse_prescription/",
                data=test_data
            )
            
            if response.status_code == 200:
                result = response.json()
                meds = result.get('medications', [])
                if meds:
                    print(f"✅ {test_case}: Found {len(meds)} medication(s)")
                    for med in meds:
                        print(f"    - {med['name']}")
                else:
                    print(f"❌ {test_case}: No medications found")
            else:
                print(f"❌ {test_case}: API error {response.status_code}")
                
        except Exception as e:
            print(f"❌ {test_case}: Test failed - {e}")

def main():
    """Run all tests"""
    print("🚀 Starting Medicine Prescription Verification System Tests\n")
    
    # Test backend connectivity and basic functionality
    if test_backend():
        # Test specific medicine extraction
        test_medicine_extraction()
        
        print("\n🎉 All tests completed!")
        print("\n💡 To use the system:")
        print("1. Start the backend: cd backend && python -m uvicorn main:app --reload")
        print("2. Start the frontend: cd frontend && streamlit run app.py")
        print("3. Open http://localhost:8501 in your browser")
    else:
        print("\n❌ Backend tests failed. Please check the backend server.")

if __name__ == "__main__":
    main()
