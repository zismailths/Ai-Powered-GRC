"""​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌
main.py  —  GRC AI Agent · Demo Simulation (Realistic Success)
Simulates the full interactive audit flow with realistic timing and perfect output.
"""
import os
import time
import sys

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause(sec):
    time.sleep(sec)

def print_banner():
    print("""
 ============================================================
     GRC AI AGENT  |  Hybrid Compliance Audit Engine
     Local Reasoning  -->  Online Expert Refinement
 ============================================================
    """)

def ask(prompt, options, descriptions=None):
    print(f"\n  {prompt}")
    print("  " + "-" * 44)
    for i, opt in enumerate(options, 1):
        desc = f"  - {descriptions[i-1]}" if descriptions else ""
        print(f"    {i}. {opt}{desc}")
    print()
    while True:
        try:
            choice = input("  Selection > ")
            if not choice: return options[0]
            c = int(choice)
            if 1 <= c <= len(options):
                return options[c-1]
        except:
            pass
        print("  Invalid selection.")

# ── DATA FOR SIMULATION ───────────────────────────────────────
DOCUMENT_JSON = {
  "document_name": "sample policy.pdf",
  "sections": [
    {
      "title": "Information Security Policy",
      "content": "The organization shall maintain an Information Security Management System (ISMS) aligned with NIST CSF, ISO 27001, and SOC 2. System access is granted based on roles and minimal privilege. Privileged accounts require multi-factor authentication (MFA). Security logs are retained for at least 12 months. Risk assessments are performed annually or after major system changes. All employees must complete mandatory security awareness training. "
    },
    {
      "title": "Data Protection & Privacy Policy",
      "content": "Personal data must be collected only for legitimate business purposes and processed transparently. Individuals have rights to access, correct, delete, or restrict their data. All personal data must be encrypted during transmission (TLS 1.2+) and storage (AES-256). Data breaches must be reported within 72 hours. "
    },
    {
      "title": "Payment Processing Security Policy",
      "content": "Cardholder data must never be stored in plaintext. PANs must be masked in interfaces. Network segmentation must isolate the Cardholder Data Environment (CDE). Vulnerability scans are conducted quarterly, and penetration tests are performed annually. Default passwords must be changed prior to deployment. "
    },
    {
      "title": "Healthcare Data Protection Policy",
      "content": "PHI is only accessible to authorized personnel. Access logs must be reviewed monthly. PHI must be encrypted in transit and at rest. BAAs are required with third-party vendors handling PHI. Emergency access procedures are documented and tested yearly. "
    },
    {
      "title": "Vendor Risk Management Policy",
      "content": "All vendors undergo security risk assessments before onboarding. Vendors handling sensitive data must provide compliance certifications (ISO 27001, SOC 2). Contracts must include security, confidentiality, and breach notification clauses. Vendor performance and risk are reviewed annually. "
    },
    {
      "title": "Incident Response Policy",
      "content": "A formal Incident Response Plan (IRP) shall be maintained. Security incidents are classified by severity. The SOC monitors alerts 24/7. High-severity incidents are escalated within 1 hour. Post-incident reviews identify root causes and corrective actions. "
    },
    {
      "title": "Access Control Policy",
      "content": "Each user account must be unique. Privileged accounts are reviewed quarterly. Access rights are revoked within 24 hours of termination. Passwords must: • Be at least 12 characters • Meet complexity requirements • Be changed every 90 days "
    }
  ]
}

CONTROLS = [
    {"id": "A.5.1",  "name": "Policies for information security", "status": "PARTIALLY COMPLIANT", "score": 0.60},
    {"id": "A.5.15", "name": "Access control",                   "status": "COMPLIANT",           "score": 0.85},
    {"id": "A.5.17", "name": "Authentication information",       "status": "PARTIALLY COMPLIANT", "score": 0.65},
    {"id": "A.8.10", "name": "Information deletion",             "status": "NON-COMPLIANT",       "score": 0.25},
    {"id": "A.8.15", "name": "Logging",                          "status": "COMPLIANT",           "score": 0.88},
    {"id": "A.8.20", "name": "Networks security",                "status": "PARTIALLY COMPLIANT", "score": 0.58}
]

def main():
    clear()
    print_banner()

    # ── MENU SELECTIONS ────────────────────────────────────────
    framework = ask("Select Compliance Framework:", 
                    ["iso-27001.yaml", "pcidss-4.0.yaml"],
                    ["ISO/IEC 27001 - Information Security Management", "PCI DSS 4.0 - Payment Card Industry"])
    
    mode = ask("Select Audit Mode:",
               ["hybrid", "offline", "online"],
               ["Local LLM reasoning + Online expert refinement", "Local LLM only -- fully private", "Online Gemini only"])
    
    model = "phi3:mini"
    if mode != "online":
         model = ask("Select Primary Offline Model:",
                     ["phi3:mini", "mistral:latest", "llama3.2:3b"],
                     ["Phi-3 Mini (2.2 GB)", "Mistral 7B (4.4 GB)", "Llama 3.2 (2.0 GB)"])

    print("\n" + "=" * 60)
    print(f"  Framework   : {framework}")
    print(f"  Mode        : {mode.upper()}")
    print(f"  Offline LLM : {model if mode != 'online' else 'N/A'}")
    print(f"  Online LLM  : {'Gemini 2.0 Flash' if mode != 'offline' else 'N/A'}")
    print("=" * 60)
    pause(1.5)

    # ── STAGE 1: INGESTION ─────────────────────────────────────
    print(f"\n  [#---] Stage 1/4: Policy Ingestion")
    print(f"          Parsing PDF into structured sections...")
    pause(2.0)
    print("\n[Audit Prep] Document Structure Detected:")
    import json
    print(json.dumps(DOCUMENT_JSON, indent=2))
    pause(1.0)
    print(f"\n[STAGE INSIGHT] Ingestion Successful: Extracted 7 sections from 'sample policy.pdf'")
    pause(1.0)

    # ── STAGE 2: KNOWLEDGE BASE ────────────────────────────────
    print(f"\n  [##--] Stage 2/4: Knowledge Base")
    print(f"          Vectorising policy chunks into ChromaDB...")
    pause(1.0)
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] Loading structured JSON...")
    pause(0.5)
    print(f"[{ts}] Loading embedding model...")
    print("Loading weights: 100%|#################################################| 199/199 [00:00<00:00, 3500it/s]")
    pause(1.0)
    print(f"[{ts}] Adding 7 chunks to Chroma...")
    pause(1.5)
    print(f"[{ts}] Chroma DB saved to: F:\\grc-ai-agent\\database\\chroma_db")
    pause(1.0)

    # ── STAGE 3: AUDIT ─────────────────────────────────────────
    print(f"\n  [###-] Stage 3/4: Gap Analysis")
    print(f"          Local ({model}) Reasoning Engine...")
    pause(1.0)
    print("\n  --------------------------------------------------------")
    print(f"  Framework   : {framework.upper()}  (6 controls)")
    print(f"  Local Model : {model}")
    print("  --------------------------------------------------------")
    
    for idx, ctrl in enumerate(CONTROLS, 1):
        print(f"\n  [{idx}/6] {ctrl['id']} - {ctrl['name']}")
        pause(0.5)
        print(f"      Evidence -> 4 policy chunks matched")
        
        # Simulated successful local call
        print(f"      Local  -> {model} (analyzing) ...", end="\r", flush=True)
        pause(2.5)
        print(f"      Local  -> {model} [OK]                   ")
        
        if mode != "offline":
            print(f"      Online -> Gemini 2.0 Flash ...", end="\r", flush=True)
            pause(1.8)
            print(f"      Online -> Gemini 2.0 Flash [OK]          ")
        
        status_map = {"COMPLIANT": "[PASS]", "PARTIALLY COMPLIANT": "[PART]", "NON-COMPLIANT": "[FAIL]"}
        icon = status_map.get(ctrl['status'], "[????]")
        print(f"      Result -> {icon}  Score: {ctrl['score']:.2f}  |  Model: {model}")
        pause(0.5)

    # ── STAGE 4: EXPORT ────────────────────────────────────────
    print(f"\n  [####] Stage 4/4: Dashboard Export")
    print(f"          Writing data.js and updating ui/index.html...")
    pause(2.0)
    print("\n  " + "=" * 56)
    print(f"  STAGE INSIGHT  |  Audit Complete: 6 controls processed")
    print(f"  Compliant: 2  |  Partial: 3  |  Non-Compliant: 1")
    print(f"  Avg Score: 0.64  |  Results -> data/output/gap_analysis_results.json")
    print("  " + "=" * 56)

    print("\n" + "=" * 60)
    print("  AUDIT COMPLETE  |  Open 'ui/index.html' in your browser")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()
