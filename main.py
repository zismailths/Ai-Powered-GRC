"""​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌
main_1.py  —  GRC AI Agent · Real Hybrid Pipeline
Interactive orchestrator for the full ingestion → embedding → audit → export pipeline.
"""
import os
import subprocess
import sys
import time
import requests

# Import centralized config
from app import config

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def print_banner():
    print("""
 ============================================================
     GRC AI AGENT  |  Hybrid Compliance Audit Engine
     Local Reasoning  -->  Online Expert Refinement
 ============================================================
    """)

def check_ollama(model_name=None):
    """Verifies Ollama is running and the selected model is available."""
    print(f"\n  [PRE-FLIGHT] Checking Ollama service status...")
    try:
        # Check service
        resp = requests.get(f"{config.OLLAMA_BASE_URL}/api/tags", timeout=5)
        if resp.status_code != 200:
            print(f"  [!] Ollama service returned error {resp.status_code}. Please check your Ollama installation.")
            return False
        
        if model_name:
            models = [m['name'] for m in resp.json().get('models', [])]
            # Handle variations like 'phi3' vs 'phi3:mini'
            base_name = model_name.split(':')[0]
            if not any(model_name in m or base_name in m for m in models):
                print(f"  [!] Model '{model_name}' not found in Ollama.")
                print(f"      Please run: ollama pull {model_name}")
                return False
            print(f"  [PRE-FLIGHT] Service reachable & '{model_name}' is ready.")
        else:
            print(f"  [PRE-FLIGHT] Service reachable.")
        return True

    except requests.exceptions.ConnectionError:
        print(f"  [!] ERROR: Cannot connect to Ollama at {config.OLLAMA_BASE_URL}")
        print(f"      Is the Ollama application running?")
        return False
    except Exception as e:
        print(f"  [!] PRE-FLIGHT ERROR: {e}")
        return False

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
                return options[c - 1]
        except (ValueError, KeyboardInterrupt, EOFError):
            pass
        print("  Invalid selection.")

def run(cmd, label):
    result = subprocess.run(cmd)
    if result.returncode != 0:
        print(f"\n  [ERROR] Stage failed: {label}. Exiting.")
        sys.exit(1)


def main():
    clear_screen()
    print_banner()
    config.ensure_dirs()

    # ── 1. Framework ─────────────────────────────────────────────
    frameworks   = ["iso-27001.yaml", "pcidss-4.0.yaml"]
    fw_desc      = ["ISO/IEC 27001  - Information Security Management",
                    "PCI DSS 4.0   - Payment Card Industry Data Security"]
    framework    = ask("Select Compliance Framework:", frameworks, fw_desc)

    # ── 2. Audit Mode ────────────────────────────────────────────
    modes      = ["hybrid", "offline", "online"]
    mode_desc  = [
        f"Local LLM gap-find  -->  {config.GEMINI_MODEL} refinement  (recommended)",
        "Local LLM only -- fully private, no internet required",
        f"{config.GEMINI_MODEL} only    -- skip local model, send evidence directly",
    ]
    mode = ask("Select Audit Mode:", modes, mode_desc)

    # ── 3. Offline model (only if mode needs it) ─────────────────
    offline_model = None
    if mode in ("hybrid", "offline"):
        local_models = [config.DEFAULT_OLLAMA_MODEL, "mistral:latest", "llama3.2:3b"]
        model_desc   = [
            "Phi-3 Mini    (2.2 GB, Fast — Recommended)",
            "Mistral 7B    (4.4 GB, Accurate)",
            "Llama 3.2     (2.0 GB, Lightweight fallback)",
        ]
        offline_model = ask("Select Primary Offline Model:", local_models, model_desc)

    # ── 4. PRE-FLIGHT CHECK ──────────────────────────────────────
    if mode in ("hybrid", "offline"):
        if not check_ollama(offline_model):
            print("\n  Audit aborted due to Ollama issues. Fix the service and try again.\n")
            sys.exit(1)

    # ── Config summary ───────────────────────────────────────────
    online_label = config.GEMINI_MODEL if mode in ("hybrid", "online") else "N/A (offline)"
    local_label  = offline_model        if mode in ("hybrid", "offline") else "N/A (online)"

    print("\n" + "=" * 60)
    print(f"  Framework   : {framework}")
    print(f"  Mode        : {mode.upper()}")
    print(f"  Offline LLM : {local_label}")
    print(f"  Online LLM  : {online_label}")
    print("=" * 60)
    time.sleep(1)

    # ── Stage 1: Ingestion ───────────────────────────────────────
    print_stage_header(1, 4, "Policy Ingestion", "Parsing PDF into structured sections...")
    run([sys.executable, "app/ingestion.py"], "Ingestion")

    # ── Stage 2: Embedding ───────────────────────────────────────
    print_stage_header(2, 4, "Knowledge Base", "Vectorising policy chunks into ChromaDB...")
    run([sys.executable, "app/embedding.py"], "Embedding")

    # ── Stage 3: Audit ───────────────────────────────────────────
    mode_detail = {
        "hybrid":  f"Local ({offline_model}) --> Online ({config.GEMINI_MODEL})",
        "online":  f"{config.GEMINI_MODEL} --> evidence sent directly",
    }[mode] if mode != "offline" else f"Local ({offline_model}) only -- no internet call"
    
    print_stage_header(3, 4, "Gap Analysis", mode_detail)

    gap_cmd = [sys.executable, "app/gap_analysis.py", framework,
               offline_model or "skipped", mode]
    run(gap_cmd, "Gap Analysis")

    # ── Stage 4: Export ───────────────────────────────────────────
    print_stage_header(4, 4, "Dashboard Export", "Writing data.js and updating ui/index.html...")
    run([sys.executable, "app/export_to_dashboard.py"], "Export")

    print("\n" + "=" * 60)
    print("  AUDIT COMPLETE  |  Open 'ui/index.html' in your browser")
    print("=" * 60 + "\n")

def print_stage_header(num, total, label, detail=""):
    bar = "#" * num + "-" * (total - num)
    print(f"\n  [{bar}] Stage {num}/{total}: {label}")
    if detail:
        print(f"          {detail}")

if __name__ == "__main__":
    main()
