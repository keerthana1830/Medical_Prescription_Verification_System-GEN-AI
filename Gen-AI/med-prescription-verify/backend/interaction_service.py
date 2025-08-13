import pandas as pd
from itertools import combinations
import os

# Use absolute path for CSV
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "drug_interactions.csv")

try:
    interactions_df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(interactions_df)} drug interactions from database")
except FileNotFoundError:
    print("drug_interactions.csv not found, using fallback data")
    interactions_df = pd.DataFrame({
        "drug1": ["Amoxicillin", "Ibuprofen", "Aspirin", "Warfarin", "Metformin"],
        "drug2": ["Ibuprofen", "Aspirin", "Warfarin", "Amoxicillin", "Warfarin"],
        "severity": ["Moderate", "High", "High", "Moderate", "High"],
        "description": ["Can increase risk of stomach upset.", "Increases risk of bleeding.", "Increases risk of bleeding.", "May alter anticoagulation.", "Can increase risk of lactic acidosis."],
        "recommendation": ["Monitor for stomach upset", "Avoid combination", "Avoid combination", "Monitor INR closely", "Monitor for lactic acidosis"],
        "alternative": ["Paracetamol", "Acetaminophen", "Acetaminophen", "Heparin", "Insulin"]
    })

def check_interactions(drug_info):
    """Check for drug interactions between extracted drugs"""
    drugs = [d['text'].strip().lower() for d in drug_info if d.get('entity') == 'DRUG']
    print(f"Drugs extracted for interaction check: {drugs}")
    
    if not drugs:
        print("No drugs extracted from input!")
        return []
    
    found_interactions = []
    
    # Check all pairs of drugs for interactions
    for d1, d2 in combinations(drugs, 2):
        print(f"Checking interaction between {d1} and {d2}")
        
        # Check both directions for interactions
        match = interactions_df[
            ((interactions_df['drug1'].str.strip().str.lower() == d1) & 
             (interactions_df['drug2'].str.strip().str.lower() == d2)) |
            ((interactions_df['drug1'].str.strip().str.lower() == d2) & 
             (interactions_df['drug2'].str.strip().str.lower() == d1))
        ]
        
        if not match.empty:
            row = match.iloc[0]
            found_interactions.append({
                "drug1": d1.capitalize(),
                "drug2": d2.capitalize(),
                "severity": row.get('severity', 'Unknown'),
                "description": row.get('description', 'Interaction detected'),
                "recommendation": row.get('recommendation', 'Consult healthcare provider')
            })
            print(f"Found interaction: {d1} + {d2} = {row.get('severity', 'Unknown')}")
    
    return found_interactions

def suggest_alternatives(drug_info, interactions):
    """Suggest safer alternatives for drugs with interactions"""
    suggestions = []
    
    for interaction in interactions:
        d1, d2 = interaction['drug1'].lower(), interaction['drug2'].lower()
        
        # Find alternatives for both drugs
        for drug in [d1, d2]:
            # Check interactions database for alternatives
            match = interactions_df[
                ((interactions_df['drug1'].str.strip().str.lower() == drug) | 
                 (interactions_df['drug2'].str.strip().str.lower() == drug))
            ]
            
            if not match.empty and "alternative" in match.columns:
                for _, row in match.iterrows():
                    alt = row['alternative']
                    if isinstance(alt, str) and alt.strip().lower() not in ["none", ""]:
                        suggestions.append({
                            "name": alt.strip(),
                            "reason": f"Alternative to {drug.capitalize()} with lower interaction risk",
                            "dosage": "Consult healthcare provider",
                            "notes": f"May be safer when taking {interaction['drug2'].capitalize()}"
                        })
        
        # Add common alternatives based on drug class
        common_alternatives = get_common_alternatives(d1)
        if common_alternatives:
            suggestions.append({
                "name": common_alternatives[0],
                "reason": "Alternative in same drug class",
                "dosage": "Consult healthcare provider",
                "notes": f"May have fewer interactions with {interaction['drug2'].capitalize()}"
            })
    
    # Remove duplicates
    unique_suggestions = []
    seen = set()
    for suggestion in suggestions:
        key = suggestion['name']
        if key not in seen:
            unique_suggestions.append(suggestion)
            seen.add(key)
    
    return unique_suggestions

def get_common_alternatives(drug_name):
    """Get common alternatives for a drug based on its class"""
    alternatives = {
        "amoxicillin": ["Azithromycin", "Clarithromycin", "Doxycycline"],
        "ibuprofen": ["Paracetamol", "Acetaminophen", "Naproxen"],
        "aspirin": ["Paracetamol", "Acetaminophen", "Ibuprofen"],
        "metformin": ["Insulin", "Sulfonylureas", "DPP-4 inhibitors"],
        "simvastatin": ["Atorvastatin", "Rosuvastatin", "Pravastatin"],
        "warfarin": ["Heparin", "Apixaban", "Rivaroxaban"]
    }
    
    drug_lower = drug_name.lower()
    return alternatives.get(drug_lower, [])
