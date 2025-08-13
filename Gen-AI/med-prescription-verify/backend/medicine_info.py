import pandas as pd
import os

# Use absolute path for CSV
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "medicines.csv")

try:
    medicine_df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(medicine_df)} medicines from database")
except Exception as e:
    print(f"Failed to load medicines.csv: {e}")
    # Fallback data
    medicine_df = pd.DataFrame({
        "medicine": ["Amoxicillin", "Ibuprofen", "Paracetamol", "Aspirin", "Metformin"],
        "dosage_range": ["250-500mg", "200-400mg", "500-1000mg", "100-500mg", "500-2000mg"],
        "side_effects": ["Nausea, rash, diarrhea", "Stomach pain, bleeding, nausea", "Liver damage in excess", "Stomach irritation, bleeding risk", "Nausea, diarrhea, lactic acidosis"],
        "warnings": ["Allergy caution", "Avoid in ulcers", "Do not exceed 4g/day", "Avoid in children under 16", "Monitor kidney function"],
        "age_restriction_min": [1, 12, 0, 16, 10],
        "interactions": ["Ibuprofen, Aspirin", "Amoxicillin, Aspirin, Warfarin", "Warfarin, Amoxicillin", "Warfarin, Ibuprofen, Metformin", "Warfarin, Contrast Dye"],
        "alternatives": ["Azithromycin, Clarithromycin", "Paracetamol, Acetaminophen", "Ibuprofen, Aspirin", "Paracetamol, Acetaminophen", "Insulin, Sulfonylureas"]
    })

def get_medicine_details(name: str):
    """Get medicine details from database or return default if not found"""
    if medicine_df.empty:
        return get_default_medicine_details(name)
    
    # Try exact match first
    match = medicine_df[medicine_df['medicine'].str.lower() == name.lower()]
    
    # If no exact match, try partial match
    if match.empty:
        match = medicine_df[medicine_df['medicine'].str.lower().str.contains(name.lower(), na=False)]
    
    if not match.empty:
        info = match.iloc[0]
        return {
            "dosage_range": info.get("dosage_range", "N/A"),
            "side_effects": info.get("side_effects", "N/A"),
            "warnings": info.get("warnings", "N/A"),
            "age_restriction_min": info.get("age_restriction_min", 0),
            "interactions": info.get("interactions", "").split(", ") if isinstance(info.get("interactions"), str) else [],
            "alternatives": info.get("alternatives", "").split(", ") if isinstance(info.get("alternatives"), str) else []
        }
    else:
        return get_default_medicine_details(name)

def get_default_medicine_details(name: str):
    """Provide default medicine details for unknown medicines"""
    # Common medicine defaults
    defaults = {
        "amoxicillin": {
            "dosage_range": "250-500mg",
            "side_effects": "Nausea, rash, diarrhea",
            "warnings": "Allergy caution",
            "age_restriction_min": 1,
            "interactions": ["Ibuprofen", "Aspirin"],
            "alternatives": ["Azithromycin", "Clarithromycin"]
        },
        "ibuprofen": {
            "dosage_range": "200-400mg",
            "side_effects": "Stomach pain, bleeding, nausea",
            "warnings": "Avoid in ulcers",
            "age_restriction_min": 12,
            "interactions": ["Amoxicillin", "Aspirin", "Warfarin"],
            "alternatives": ["Paracetamol", "Acetaminophen"]
        },
        "paracetamol": {
            "dosage_range": "500-1000mg",
            "side_effects": "Liver damage in excess",
            "warnings": "Do not exceed 4g/day",
            "age_restriction_min": 0,
            "interactions": ["Warfarin", "Amoxicillin"],
            "alternatives": ["Ibuprofen", "Aspirin"]
        }
    }
    
    name_lower = name.lower()
    if name_lower in defaults:
        return defaults[name_lower]
    else:
        # Generic default for unknown medicines
        return {
            "dosage_range": "Consult doctor",
            "side_effects": "Consult doctor",
            "warnings": "Consult doctor",
            "age_restriction_min": 0,
            "interactions": [],
            "alternatives": []
        }
