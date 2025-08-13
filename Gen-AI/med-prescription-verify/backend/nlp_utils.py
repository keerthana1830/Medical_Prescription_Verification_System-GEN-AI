from transformers import pipeline
import re

# Initialize NER pipeline
try:
    ner_pipe = pipeline(
        "ner",
        aggregation_strategy="simple",
        model="d4data/biomedical-ner-all",
        tokenizer="d4data/biomedical-ner-all"
    )
except Exception as e:
    print(f"NER model load failed: {e}")
    ner_pipe = None


def find_dosage_near_drug(text, drug_name, dosage_patterns):
    """
    Find dosage information near a drug name in the text.
    Looks within ±150 characters of the drug mention.
    """
    try:
        drug_index = text.lower().find(drug_name.lower())
        if drug_index != -1:
            start = max(0, drug_index - 150)
            end = min(len(text), drug_index + 150)
            window = text[start:end]

            for pattern in dosage_patterns:
                match = re.search(pattern, window, re.IGNORECASE)
                if match:
                    return f"{match.group(1)}{match.group(2)}"
        return ""
    except Exception as e:
        print(f"Error finding dosage for {drug_name}: {e}")
        return ""


def extract_drug_info(text):
    """
    Extract drug names and dosages from a given text.
    Uses NER if available, otherwise falls back to regex matching.
    """
    if not text or text.strip() == "":
        print("No text provided for drug extraction")
        return []

    results = []

    # Common medicines for fallback matching
    common_medicines = [
        'amoxicillin', 'ibuprofen', 'paracetamol', 'aspirin', 'metformin',
        'atorvastatin', 'lisinopril', 'simvastatin', 'omeprazole', 'warfarin',
        'gabapentin', 'levothyroxine', 'prednisone', 'fluoxetine', 'metoprolol',
        'furosemide', 'hydrochlorothiazide', 'ranitidine', 'clopidogrel',
        'azithromycin', 'clarithromycin', 'ceftriaxone', 'clindamycin',
        'tramadol', 'alprazolam', 'zolpidem', 'sildenafil', 'tamsulosin',
        'amiodarone', 'allopurinol', 'rifampin', 'linezolid', 'carbamazepine',
        'diazepam', 'fluvoxamine', 'nitroglycerin', 'glyburide', 'insulin',
        'morphine', 'codeine', 'oxycodone', 'hydrocodone', 'acetaminophen',
        'naproxen', 'celecoxib', 'diclofenac', 'meloxicam', 'indomethacin',
        'penicillin', 'cephalexin', 'doxycycline', 'ciprofloxacin', 'levofloxacin',
        'vancomycin', 'gentamicin', 'tobramycin', 'amikacin', 'colistin',
        'fluconazole', 'itraconazole', 'voriconazole', 'posaconazole',
        'acyclovir', 'valacyclovir', 'ganciclovir', 'valganciclovir',
        'lamivudine', 'zidovudine', 'efavirenz', 'nevirapine', 'ritonavir',
        'lopinavir', 'darunavir', 'atazanavir', 'raltegravir', 'dolutegravir'
    ]

    # Dosage patterns
    dosage_patterns = [
        r'\b(\d+(?:\.\d+)?)\s*(mg|mcg|g|ml|tablet|capsule|injection|dose|tab|cap)\b',
        r'\b(\d+(?:\.\d+)?)\s*(milligram|microgram|gram|milliliter)\b',
        r'\b(\d+(?:\.\d+)?)\s*(times?|x)\s*(daily|day|hour|hr)\b',
        r'\b(\d+(?:\.\d+)?)\s*(per|every)\s*(day|hour|dose)\b'
    ]

    # 1️⃣ NER Extraction
    if ner_pipe:
        try:
            entities = ner_pipe(text)
            for ent in entities:
                label = ent['entity_group'].upper()
                token = ent['word']

                if token.startswith("##"):
                    token = token[2:]

                if label in ["DRUG", "CHEMICAL", "MED"]:
                    dosage = find_dosage_near_drug(text, token, dosage_patterns)
                    results.append({
                        "entity": "DRUG",
                        "text": token.strip(),
                        "dosage": dosage
                    })
        except Exception as e:
            print(f"NER extraction failed: {e}")

    # 2️⃣ Fallback: Common medicines list
    if not results:
        text_lower = text.lower()
        for medicine in common_medicines:
            if medicine in text_lower:
                dosage = find_dosage_near_drug(text, medicine, dosage_patterns)
                results.append({
                    "entity": "DRUG",
                    "text": medicine.capitalize(),
                    "dosage": dosage
                })

    # 3️⃣ Capitalized words that look like drug names
    medicine_pattern = r'\b[A-Z][a-z]+(?:[-\s][A-Z][a-z]+)*\b'
    potential_medicines = re.findall(medicine_pattern, text)
    skip_words = ['Take', 'With', 'Food', 'Water', 'Daily', 'Twice', 'Three', 'Times']

    for med in potential_medicines:
        if (med.lower() not in [r['text'].lower() for r in results]
                and len(med) > 3
                and med not in skip_words):
            dosage = find_dosage_near_drug(text, med, dosage_patterns)
            results.append({
                "entity": "DRUG",
                "text": med,
                "dosage": dosage
            })

    # 4️⃣ Remove duplicates
    unique_results = []
    seen = set()
    for res in results:
        name_lower = res['text'].lower()
        if name_lower not in seen:
            unique_results.append(res)
            seen.add(name_lower)

    print(f"Extracted drugs: {unique_results}")
    return unique_results


# Example test
if __name__ == "__main__":
    sample_text = "Patient should take Amoxicillin 500mg twice daily and Ibuprofen 200mg after meals."
    extract_drug_info(sample_text)
