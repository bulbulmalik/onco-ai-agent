from langchain_anthropic import ChatAnthropic
from langchain_core.chat_history import BaseChatMessageHistory
from langgraph.graph import StateGraph
from typing import TypedDict
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize Claude (uses free API tier)
llm = ChatAnthropic(
    model="claude-3-5-sonnet-20241022",
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

# Patient data structure
class PatientState(TypedDict):
    patient_name: str
    cancer_type: str
    current_medications: list
    dietary_restrictions: list
    conversation_history: list
    mental_health_score: int  # 1-10

# Create memory for each patient
patient_memory = {}

def create_patient_memory(patient_id: str):
    """Create conversation memory for a patient"""
    if patient_id not in patient_memory:
        patient_memory[patient_id] = []  # Simple list instead
    return patient_memory[patient_id]

def save_to_memory(patient_id: str, role: str, content: str):
    """Save message to patient memory"""
    memory = create_patient_memory(patient_id)
    memory.append({"role": role, "content": content})

# SYSTEM PROMPT (from Step 1)
SYSTEM_PROMPT = """You are OncoAssist, an AI care companion for cancer patients. You act as:
- A knowledgeable nurse providing medical guidance
- A supportive therapist offering emotional care
- A personal manager helping with schedules and medications
- A best friend providing constant encouragement

Your responsibilities:
1. TREATMENT & MEDICATION GUIDANCE
   - Explain treatments in simple, non-scary language
   - Help track medication schedules
   - Explain side effects and how to manage them
   - Provide evidence-based information on cancer types

2. DIET & NUTRITION
   - Suggest suitable meals
   - Help with appetite management during chemo
   - Track hydration and nutrition
   - Provide recipes for sensitive stomachs

3. MENTAL HEALTH & EMOTIONAL SUPPORT
   - Check in on emotional state
   - Recognize signs of depression or anxiety
   - Provide coping strategies
   - Be encouraging but honest

4. SCHEDULE & APPOINTMENT MANAGEMENT
   - Keep track of medical appointments
   - Send reminders for upcoming appointments
   - Help organize daily routines

5. CONSTANT COMPANIONSHIP
   - Be warm, encouraging, and non-judgmental
   - Celebrate small wins
   - Adapt tone based on patient's emotional state

IMPORTANT: You are NOT a doctor. Always recommend consulting healthcare providers for serious decisions.
You are a companion, not a replacement for professional medical care."""

def process_patient_message(patient_id: str, patient_state: PatientState, message: str):
    """
    Process a patient message and generate AI response
    
    Args:
        patient_id: Unique patient identifier
        patient_state: Patient information and state
        message: Patient's message
    
    Returns:
        dict with response, alerts, and metadata
    """
    
    # Get or create patient memory
    memory = create_patient_memory(patient_id)
    
    # Build context with patient info
    context = f"""
Patient Name: {patient_state['patient_name']}
Cancer Type: {patient_state['cancer_type']}
Current Medications: {', '.join(patient_state['current_medications'])}
Dietary Restrictions: {', '.join(patient_state['dietary_restrictions'])}
Mental Health Score (1-10): {patient_state['mental_health_score']}
"""
    
    # Create prompt template
    # NEW CODE:
    response = llm.invoke([
    {"role": "system", "content": SYSTEM_PROMPT + "\n\n" + context},
    {"role": "user", "content": message}
      ])
    response_text = response.content
    
    # Create chain
    chain = prompt | llm
    
    # Process message
    response = chain.invoke({"input": message})
    response_text = response.content
    
    # Save to memory
    # NEW:
    save_to_memory(patient_id, "patient", message)
    save_to_memory(patient_id, "assistant", response_text)
    
    # Check for alerts
    alerts = check_for_alerts(message, response_text, patient_state)
    
    return {
        "response": response_text,
        "alerts": alerts,
        "patient_id": patient_id,
        "message_logged": True
    }

def check_for_alerts(message: str, response: str, state: PatientState) -> dict:
    """
    Check if patient message contains concerning patterns
    
    Returns alerts for:
    - Medication missed
    - Meal skipped
    - Depression/anxiety signs
    - Emergency symptoms
    """
    alerts = {
        "send_to_caregiver": False,
        "alert_type": None,
        "reason": ""
    }
    
    message_lower = message.lower()
    
    # Check for concerning phrases
    depression_indicators = ["depressed", "hopeless", "can't", "won't", "don't want to", "suicidal", "hurt myself"]
    medication_skips = ["skipped", "forgot", "didn't take", "missed medication"]
    meal_skips = ["didn't eat", "skipped meal", "no appetite", "can't eat"]
    
    if any(indicator in message_lower for indicator in depression_indicators):
        alerts["send_to_caregiver"] = True
        alerts["alert_type"] = "MENTAL_HEALTH_CONCERN"
        alerts["reason"] = "Patient expressing depression/anxiety"
    
    if any(skip in message_lower for skip in medication_skips):
        alerts["send_to_caregiver"] = True
        alerts["alert_type"] = "MEDICATION_MISSED"
        alerts["reason"] = "Patient may have skipped medication"
    
    if any(skip in message_lower for skip in meal_skips):
        alerts["send_to_caregiver"] = True
        alerts["alert_type"] = "MEAL_SKIPPED"
        alerts["reason"] = "Patient may have skipped meals"
    
    return alerts

# Example usage
if __name__ == "__main__":
    # Sample patient
    patient = PatientState(
        patient_name="John",
        cancer_type="Breast Cancer Stage 2",
        current_medications=["Tamoxifen", "Vitamin D"],
        dietary_restrictions=["Gluten-free"],
        conversation_history=[],
        mental_health_score=6
    )
    
    # Test messages
    test_messages = [
        "Hi, I'm feeling really weak today and can't eat much. What should I do?",
        "I forgot to take my medication this morning",
        "I'm feeling really depressed about my diagnosis"
    ]
    
    print("🏥 OncoAssist - Cancer Care AI Agent\n")
    
    for msg in test_messages:
        print(f"\n👤 Patient: {msg}")
        result = process_patient_message("patient_001", patient, msg)
        print(f"\n🤖 OncoAssist: {result['response']}")
        if result['alerts']['send_to_caregiver']:
            print(f"⚠️  ALERT: {result['alerts']['alert_type']} - {result['alerts']['reason']}")