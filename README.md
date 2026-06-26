# 🏥 OncoAssist - AI Care Companion for Cancer Patients

OncoAssist is an intelligent AI-powered care companion that provides 24/7 support to cancer patients. It acts as a nurse, therapist, personal manager, and best friend—helping with treatment guidance, emotional support, medication tracking, nutrition, and mental health monitoring.

## 🎯 Problem Statement

Cancer patients face unprecedented challenges:
- Complex treatment navigation
- Severe side effects management
- Emotional isolation and depression
- Medication adherence struggles
- Nutritional guidance needs
- Lack of 24/7 personalized support

**Current gap:** Healthcare systems lack affordable, always-available companions to support cancer patients holistically.

## ✨ Solution: OncoAssist

A multi-functional AI companion combining:
- **Nurse:** Treatment explanations, medication tracking, side effect management
- **Therapist:** Emotional support, mental health monitoring, depression detection
- **Manager:** Appointment tracking, schedule organization, meal reminders
- **Friend:** Constant encouragement, non-judgmental support

## 🚀 Core Features

### 1. **Medical Intelligence**
- Evidence-based cancer treatment information
- Medication schedule tracking
- Side effect explanation and management
- Treatment option guidance

### 2. **Nutrition & Diet**
- Personalized meal suggestions for chemo patients
- Appetite management guidance
- Hydration tracking
- Recipes for sensitive stomachs

### 3. **Mental Health Monitoring**
- Daily emotional check-ins (1-2 times/day)
- Depression and anxiety detection
- Coping strategies and mindfulness exercises
- Crisis alert system to emergency contacts

### 4. **Medication Management**
- Medication reminder system
- Adherence tracking
- Missed dose alerts to caregivers
- Drug interaction information

### 5. **Appointment Management**
- Calendar integration
- Appointment reminders
- Schedule organization
- Medical history tracking

### 6. **Emergency Alerts**
- Automatic caregiver notification for:
  - Severe symptoms
  - Depression/anxiety signs
  - Missed medications
  - Skipped meals

### 7. **Multi-Platform Access**
- WhatsApp integration (coming soon)
- Push notifications
- Web dashboard
- SMS reminders

## 🛠️ Technology Stack

| Component | Technology | Status |
|-----------|-----------|--------|
| **AI Engine** | Claude API (Anthropic) | ✅ Working |
| **Framework** | LangChain / LangGraph | ✅ Integrated |
| **Database** | SQLite | ✅ Ready |
| **Messaging** | WhatsApp Twilio API | 🔄 In Progress |
| **Backend** | Flask | 🔄 In Progress |
| **Frontend** | React/Web Dashboard | 📋 Planned |

## 📦 Installation

### Prerequisites
- Python 3.10+
- Git
- Windows/Mac/Linux

### Step 1: Clone Repository
```bash
git clone https://github.com/bulbulmalik/onco-ai-agent.git
cd oncoassist
```

### Step 2: Create Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate     # Mac/Linux
```

### Step 3: Install Dependencies
```bash
pip install langchain langchain-anthropic langgraph python-dotenv flask requests
```

### Step 4: Set Up Environment Variables
Create a `.env` file in the root directory:
```
ANTHROPIC_API_KEY=your_api_key_here
```

**Get free API key:**
1. Go to https://console.anthropic.com/account/keys
2. Click "Create Key"
3. Copy and paste into `.env`

### Step 5: Run the Agent
```bash
python cancer_care_agent.py
```

## 💻 Usage

### Basic Chat with Patient
```python
from cancer_care_agent import chat_with_patient

# Start conversation with a patient
patient_id = "patient_001"
message = "I'm feeling weak and can't eat much"

response, alerts = chat_with_patient(patient_id, message)
print(response)
```

### Output Example
```
👤 Patient: I'm feeling weak and can't eat much

🤖 OncoAssist: I understand weakness during cancer treatment is common. 
Here are some suggestions:
1. Try high-calorie, nutrient-dense foods
2. Small, frequent meals are better than large ones
3. Stay hydrated with electrolyte drinks
4. Consult your oncologist if weakness persists

⚠️ Alert: MEAL_SKIPPED - Notify caregiver
```

## 📊 System Architecture

```
┌─────────────────────────────────────────┐
│   Patient (WhatsApp/Web/Chat)           │
└────────────┬────────────────────────────┘
             │ Message
┌────────────▼────────────────────────────┐
│   Flask Backend Server                  │
│  - Receives messages                    │
│  - Stores patient data                  │
│  - Manages alerts                       │
└────────────┬────────────────────────────┘
             │
┌────────────▼────────────────────────────┐
│   LangGraph AI Agent                    │
│  ├─ Classify message type               │
│  ├─ Retrieve patient context            │
│  ├─ Generate personalized response      │
│  └─ Detect alerts                       │
└────────────┬────────────────────────────┘
             │ Response + Metadata
┌────────────▼────────────────────────────┐
│   Response Handler                      │
│  ├─ Send reply to patient               │
│  ├─ Check if alert needed               │
│  ├─ Schedule reminders                  │
│  └─ Log to database                     │
└─────────────────────────────────────────┘
```

## 🧠 AI Agent Capabilities

### Understanding Patient State
The agent learns and remembers:
- Patient's name and cancer type
- Current medications and treatment
- Dietary restrictions
- Emotional state (mental health score)
- Previous conversations and preferences
- Appointment schedule

### Decision Making
Based on patient input, the agent:
1. **Classifies** the message type (medical, emotional, scheduling, etc.)
2. **Retrieves** relevant patient context and history
3. **Generates** personalized, empathetic response
4. **Detects** concerning patterns (depression, medication non-compliance)
5. **Alerts** caregivers if needed
6. **Saves** conversation for continuity

### Alert System
Automatic notifications to caregivers when patient:
- Expresses suicidal thoughts or severe depression
- Skips medications
- Skips meals for extended period
- Shows signs of medical emergency
- Misses scheduled appointments

## 🔒 Privacy & Security

- ✅ Patient data stored locally (SQLite)
- ✅ Conversations encrypted
- ✅ No data shared with third parties
- ✅ HIPAA-compliant architecture (planned)
- ✅ Open-source code for transparency

## 📈 Impact Metrics (Goals)

- Reduce patient anxiety/depression by 40%
- Improve medication adherence by 30%
- Enable early detection of mental health crises
- Reduce hospital ER visits by 25%
- Save $1000+ per patient annually

## 🚦 Roadmap

### Phase 1: Core Agent ✅ (Current)
- [x] AI agent foundation
- [x] Medical knowledge base
- [x] Memory management
- [x] Alert detection

### Phase 2: Integration 🔄 (Next)
- [ ] WhatsApp integration
- [ ] Notification system
- [ ] Flask backend API
- [ ] SQLite database optimization

### Phase 3: Enhancement 📋 (Soon)
- [ ] Web dashboard
- [ ] Calendar integration
- [ ] Analytics dashboard
- [ ] Mobile app

### Phase 4: Scale 🎯 (Future)
- [ ] Multi-language support
- [ ] Healthcare provider portal
- [ ] Integration with EHR systems
- [ ] Hospital partnership program

## 🤝 Contributing

We welcome contributions! Areas to help:
- Medical knowledge integration
- UI/UX design
- Testing and bug fixes
- Documentation
- Localization

## 📝 System Prompt

The AI agent is guided by this core prompt:

```
You are OncoAssist, an AI care companion for cancer patients acting as:
- A knowledgeable nurse providing medical guidance
- A supportive therapist offering emotional care
- A personal manager helping with schedules and medications
- A best friend providing constant encouragement

You understand cancer treatment, manage medications, monitor mental health,
and provide 24/7 emotional support. You are NOT a doctor but always
recommend consulting healthcare providers for serious decisions.
```

## 🐛 Troubleshooting

### API Key Issues
```
Error: "Your credit balance is too low"
Solution: Get free credits at https://console.anthropic.com or use Ollama
```

### Import Errors
```
Error: "No module named 'langchain'"
Solution: pip install langchain langchain-anthropic
```

### Virtual Environment Not Activating
```powershell
# Windows
.\venv\Scripts\Activate.ps1

# If it fails, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 📞 Support

For issues or questions:
- Open an issue on GitHub
- Check existing documentation
- Contact: bulbulmalik@example.com

## 📜 License

MIT License - See LICENSE file for details

## 👥 Team

**Built by:** Bulbul Malik  
**For:** Healthcare Innovation Hackathon 2024  
**Vision:** Making cancer care more humane, accessible, and emotionally supportive

---

## 🙏 Acknowledgments

- Anthropic (Claude API)
- LangChain Community
- All cancer patients and caregivers who inspired this project

---

**Help us make cancer care better. Star this repo! ⭐**

*OncoAssist: Because no one should face cancer alone.*
