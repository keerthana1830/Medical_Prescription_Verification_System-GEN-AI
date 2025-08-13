import pandas as pd
import os

# Use absolute path for CSV
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "drug_data.csv")

try:
    drug_data = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(drug_data)} drugs for age/dosage checking")
except Exception as e:
    print(f"Failed to load drug_data.csv: {e}")
    # Fallback data
    drug_data = pd.DataFrame({
        "drug": ["Amoxicillin", "Ibuprofen", "Paracetamol", "Aspirin", "Metformin", "Atorvastatin", "Simvastatin"],
        "min_age": [1, 12, 0, 16, 10, 18, 18],
        "max_dosage_mg": [500, 400, 1000, 500, 2000, 80, 80]
    })

def check_age_dosage(drug_info, age):
    """Check age-based dosage restrictions and issues"""
    issues = []
    
    for item in drug_info:
        if item['entity'] == "DRUG":
            drug_name = item['text'].strip()
            extracted_dosage = item.get('dosage', '')
            
            # Check age restrictions
            match = drug_data[drug_data['drug'].str.lower() == drug_name.lower()]
            if not match.empty:
                min_age = match.iloc[0]['min_age']
                max_dosage = match.iloc[0]['max_dosage_mg']
                
                if age < min_age:
                    issues.append({
                        "type": "Age Restriction",
                        "message": f"{drug_name} is not recommended for patients under {min_age} years"
                    })
                
                # Check if extracted dosage exceeds maximum
                if extracted_dosage:
                    try:
                        # Extract numeric value from dosage string
                        import re
                        dosage_match = re.search(r'(\d+(?:\.\d+)?)', extracted_dosage)
                        if dosage_match:
                            dosage_value = float(dosage_match.group(1))
                            if dosage_value > max_dosage:
                                issues.append({
                                    "type": "Dosage Warning",
                                    "message": f"{drug_name} dosage {extracted_dosage} exceeds maximum recommended {max_dosage}mg"
                                })
                    except:
                        pass
            else:
                # Drug not in database, add generic warning
                issues.append({
                    "type": "Information Missing",
                    "message": f"{drug_name} not in database - consult healthcare provider for age and dosage recommendations"
                })
    
    return issues

def get_drug_safety_info(drug_name, age):
    """Get comprehensive safety information for a drug"""
    match = drug_data[drug_data['drug'].str.lower() == drug_name.lower()]
    
    if not match.empty:
        info = match.iloc[0]
        return {
            "min_age": info['min_age'],
            "max_dosage": info['max_dosage_mg'],
            "age_safe": age >= info['min_age'],
            "recommendations": get_age_based_recommendations(drug_name, age)
        }
    else:
        return {
            "min_age": 18,  # Default to adult
            "max_dosage": 0,
            "age_safe": age >= 18,
            "recommendations": "Consult healthcare provider for specific recommendations"
        }

def get_age_based_recommendations(drug_name, age):
    """Get age-specific recommendations for drugs"""
    recommendations = {
        "amoxicillin": {
            "infant": "Use liquid formulation, monitor for side effects",
            "child": "Standard dosing, monitor for allergic reactions",
            "adult": "Standard dosing, monitor for side effects"
        },
        "ibuprofen": {
            "child": "Use weight-based dosing, avoid in stomach ulcers",
            "adult": "Standard dosing, take with food if stomach sensitive"
        },
        "paracetamol": {
            "infant": "Use weight-based dosing, do not exceed 4 doses per day",
            "child": "Use weight-based dosing, monitor for liver issues",
            "adult": "Standard dosing, do not exceed 4g per day"
        }
    }
    
    drug_lower = drug_name.lower()
    if drug_lower in recommendations:
        if age < 2:
            return recommendations[drug_lower].get("infant", "Consult healthcare provider")
        elif age < 18:
            return recommendations[drug_lower].get("child", "Consult healthcare provider")
        else:
            return recommendations[drug_lower].get("adult", "Consult healthcare provider")
    else:
        return "Consult healthcare provider for specific recommendations"
