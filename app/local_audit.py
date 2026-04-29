"""​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌
app/local_audit.py
Offline gap analysis using Ollama local models (Mistral, Phi-3, Llama).
"""
import requests

# Import centralized config
try:
    from . import config
except ImportError:
    import config

def analyze(requirement: str, evidence: str, model_order: list = None) -> tuple[str, str]:
    if model_order is None:
        model_order = [config.DEFAULT_OLLAMA_MODEL]

    url = f"{config.OLLAMA_BASE_URL}/api/generate"

    # Define prompt
    prompt = (
        "[LOCAL AUDITOR] Identify compliance gaps only. Be brief and specific.\n"
        f"REQUIREMENT: {requirement}\n"
        f"POLICY EVIDENCE:\n{evidence}\n\n"
        "List each missing control on its own line. If no gaps, write NONE."
    )

    # Warm-up check for the selected model
    try:
        requests.post(url, json={"model": model_order[0], "prompt": "ok", "stream": False}, timeout=10)
    except:
        pass

    for model in model_order:
        try:
            print(f"      Local  -> {model} (analyzing) ...", end="\r", flush=True)
            response = requests.post(url, json={
                "model": model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "num_predict": 250, 
                    "temperature": 0.1,
                    "num_ctx": 4096,  # Increased for larger context
                    "repeat_penalty": 1.1
                }
            }, timeout=300) 

            if response.status_code == 200:
                text = response.json().get("response", "").strip()
                print(f"      Local  -> {model} [OK]                    ")
                return text, model

            print(f"      Local  -> {model} [HTTP {response.status_code}] ")
        except requests.exceptions.Timeout:
            print(f"      Local  -> {model} [TIMEOUT]              ")
        except Exception as e:
            print(f"      Local  -> {model} [ERROR: {str(e)[:100]}]".ljust(100))
            continue

    return "Local analysis unavailable — evidence passed directly.", "fallback"
