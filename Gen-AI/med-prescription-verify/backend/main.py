from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time
import logging
from . import medicine_info
from . import interaction_service
from . import drug_database
from .nlp_utils import extract_drug_info

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Medicine Prescription Verification API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PrescriptionRequest(BaseModel):
    text: str

@app.get("/")
async def root():
    return {"message": "Medicine Prescription Verification API"}

@app.post("/verify_prescription")
async def verify_prescription(request: PrescriptionRequest):
    """Verify prescription from text input"""
    start_time = time.time()
    
    try:
        # Validate input
        if not request.text or not request.text.strip():
            raise HTTPException(status_code=400, detail="Text input is required")
        
        logger.info(f"Processing prescription text: {len(request.text)} characters")
        
        # Extract drug information from text
        extracted_drugs = extract_drug_info(request.text)
        logger.info(f"Extracted {len(extracted_drugs)} drugs from text")
        
        if not extracted_drugs:
            return {
                "message": "No medications detected in the prescription text.",
                "suggestions": [
                    "Check spelling of medicine names",
                    "Ensure medicine names are clearly written",
                    "Try using generic names instead of brand names",
                    "Include dosage information (e.g., 500mg, 10ml)"
                ],
                "medicines": [],
                "interactions": [],
                "alternatives": [],
                "age_dosage_warnings": [],
                "safety_info": {},
                "processing_summary": {
                    "medicines_found": 0,
                    "interactions_found": 0,
                    "processing_time_ms": int((time.time() - start_time) * 1000),
                    "input_type": "text",
                    "text_length": len(request.text)
                }
            }
        
        # Get medicine details
        medicines = []
        for drug in extracted_drugs:
            medicine_details = medicine_info.get_medicine_details(drug['text'])
            medicines.append({
                "name": drug['text'],
                "dosage": drug['dosage'] or "Not specified",
                "side_effects": medicine_details.get('side_effects', 'Information not available'),
                "warnings": medicine_details.get('warnings', 'Information not available'),
                "age_restriction": f"Minimum age: {medicine_details.get('age_restriction_min', 'No restrictions')}",
                "interactions": medicine_details.get('interactions', []),
                "alternatives": medicine_details.get('alternatives', [])
            })
        
        # Check for drug interactions
        interactions = []
        if len(medicines) > 1:
            interactions = interaction_service.check_interactions(extracted_drugs)
        
        # Get alternatives for interactions
        alternatives = []
        if interactions:
            alternatives = interaction_service.suggest_alternatives(extracted_drugs, interactions)
        
        # Check age and dosage restrictions (using default age 18 for adults)
        age_dosage_warnings = drug_database.check_age_dosage(extracted_drugs, 18)
        
        # Get safety information
        safety_info = {
            "general_tips": [
                "Take medicines exactly as prescribed",
                "Don't skip doses or double up",
                "Store medicines properly",
                "Check expiration dates",
                "Keep medicines out of reach of children"
            ],
            "home_care": [
                "Rest when needed",
                "Stay hydrated",
                "Eat a balanced diet",
                "Monitor for side effects",
                "Contact doctor if concerned"
            ]
        }
        
        processing_time = int((time.time() - start_time) * 1000)
        
        logger.info(f"Processing completed in {processing_time}ms")
        
        return {
            "medicines": medicines,
            "interactions": interactions,
            "alternatives": alternatives,
            "age_dosage_warnings": age_dosage_warnings,
            "safety_info": safety_info,
            "extracted_text": request.text,
            "processing_summary": {
                "medicines_found": len(medicines),
                "interactions_found": len(interactions),
                "processing_time_ms": processing_time,
                "input_type": "text",
                "text_length": len(request.text)
            }
        }
        
    except Exception as e:
        logger.error(f"Error processing prescription: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "services": ["medicine_info", "interaction_service", "drug_database"]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
