# 🍯 AI-Powered Honeypot — PFA Project

## Architecture
- **Cowrie** — SSH Honeypot with AI responses (Groq LLaMA)
- **Dionaea** — Multi-protocol Honeypot (FTP, SMB, MSSQL)
- **ELK Stack** — Log aggregation & visualization
- **Groq AI** — Automated attack analysis & reporting

## Setup

### 1. Clone & Install Cowrie
```bash
git clone https://github.com/cowrie/cowrie.git
cd cowrie
python3 -m venv cowrie-env
source cowrie-env/bin/activate
pip install -r requirements.txt
pip install -e .
```

### 2. Configure AI Backend
```bash
cp src/cowrie/shell/claude_backend.py.example \
   src/cowrie/shell/claude_backend.py
export GROQ_API_KEY="your_key_here"
```

### 3. Start Services
```bash
# Cowrie
cowrie start

# Dionaea
docker run -d --name dionaea \
  -p 21:21 -p 445:445 -p 1433:1433 \
  dionaea-local

# ELK Stack (on monitoring machine)
cd elk-honeypot && docker compose up -d
```

### 4. Generate Report
```bash
source honeypot-env/bin/activate
python3 honeypot.py 24
```

## Results
- Real-time attack detection
- AI-powered fake responses
- Automated security reports
- MITRE ATT&CK analysis
