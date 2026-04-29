"""​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌
app/gap_analysis.py
Orchestrator: loads framework + evidence, then runs audit in the selected mode.
"""
import chromadb
import yaml
import json
import sys
import os
from chromadb.utils import embedding_functions

# Import centralized config
try:
    from . import config
except ImportError:
    import config

# ── Local engines ───────────────────────────────────────────────
# Import sibling modules cleanly regardless of working directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)
from local_audit      import analyze   as local_analyze
from online_refinement import refine   as online_refine

# ── Vector store ────────────────────────────────────────────────
embedding_fn  = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name=config.EMBEDDING_MODEL_PATH)
chroma_client = chromadb.PersistentClient(path=config.CHROMA_DB_PATH)
collection    = chroma_client.get_collection(name="policies", embedding_function=embedding_fn)


# ── Helpers ─────────────────────────────────────────────────────
def load_framework(yaml_path: str) -> dict:
    with open(yaml_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def mock_score(local_gaps: str, evidence: str) -> dict:
    """Simple keyword scorer used in offline-only mode."""
    text = (local_gaps + " " + evidence).lower()
    gap_kw  = ["missing", "no evidence", "not found", "absent", "lack",
                "none", "not defined", "gap", "unclear", "no mention"]
    part_kw = ["partial", "incomplete", "limited", "not fully", "some", "basic"]
    gh = sum(1 for k in gap_kw  if k in text)
    ph = sum(1 for k in part_kw if k in text)

    if gh >= 2:
        status, score = "NON-COMPLIANT",      round(max(0.10, 0.40 - gh * 0.05), 2)
    elif gh == 1 or ph >= 1:
        status, score = "PARTIALLY COMPLIANT", round(min(0.75, 0.55 + ph * 0.05), 2)
    else:
        status, score = "COMPLIANT",           0.85

    lines = [l.strip() for l in local_gaps.split("\n") if l.strip() and len(l.strip()) > 10]
    gaps  = [f"• {l}" for l in lines[:3]] or ["• No specific gaps identified."]
    return {
        "status": status, "score": score,
        "gaps": gaps,
        "recommendation": [
            "1. Review the requirement against current documentation.",
            "2. Update policy sections to close identified gaps.",
            "3. Validate changes with an internal audit cycle.",
        ],
        "rationale": f"[Offline] Score {score:.2f} based on {gh} gap / {ph} partial indicators.",
        "references": ["Local analysis only — no online refinement applied."]
    }


# ── Main audit loop ─────────────────────────────────────────────
def run_audit(framework_yaml: str, mode: str, model_order: list) -> dict:
    """
    mode: 'hybrid' | 'offline' | 'online'
    """
    # Resolve framework path
    if not os.path.exists(framework_yaml):
        yaml_path = os.path.abspath(
            os.path.join(config.DATA_DIR, "frameworks", framework_yaml))
    else:
        yaml_path = framework_yaml

    if not os.path.exists(yaml_path):
        print(f"  [ERROR] Framework file not found: {yaml_path}")
        return {}

    framework_name = os.path.basename(yaml_path).replace(".yaml", "").upper()
    fw_data  = load_framework(yaml_path)
    controls = [c for c in fw_data["objects"]["framework"]["requirement_nodes"]
                if c.get("assessable")]
    total    = len(controls)

    # ── Load existing local gap cache (used by online mode) ──────
    gap_cache = {}
    if mode == "online" and os.path.exists(config.LOCAL_GAPS_CACHE):
        with open(config.LOCAL_GAPS_CACHE, "r", encoding="utf-8") as f:
            gap_cache = json.load(f)
        print(f"\n  [CACHE] Loaded local gaps cache ({len(gap_cache)} controls) from previous run.")

    online_label = config.GEMINI_MODEL if mode in ("hybrid", "online") else "offline-only"
    local_label  = model_order[0] if mode in ("hybrid", "offline") else "from-cache or skipped"

    results = {
        "metadata": {
            "framework":       framework_name,
            "mode":            mode,
            "total_controls":  total,
            "generated_by":    f"[{mode.upper()}] Local: {local_label}  |  Online: {online_label}"
        },
        "findings": []
    }

    print(f"\n  Framework   : {framework_name}  ({total} controls)")
    print(f"  Mode        : {mode.upper()}")
    print(f"  Local Model : {local_label}")
    print(f"  Online Model: {online_label}")
    print("  " + "-" * 56)

    # ── Per-control audit loop ───────────────────────────────────
    local_gaps_to_save = {}

    for idx, control in enumerate(controls, 1):
        ref_id = control["ref_id"]
        name   = control["name"]
        desc   = control.get("description", "")

        print(f"\n  [{idx}/{total}] {ref_id} - {name}")

        # ── Vector retrieval ────────────────────────────────
        q               = collection.query(query_texts=[f"{name} {desc}"], n_results=config.TOP_N_RESULTS)
        evidence_texts  = q["documents"][0]
        evidence_joined = "\n---\n".join(evidence_texts)
        print(f"      Evidence -> {len(evidence_texts)} policy chunks matched")

        # ── Local stage ─────────────────────────────────────
        if mode in ("hybrid", "offline"):
            local_gaps, model_used = local_analyze(
                f"{name}: {desc}", evidence_joined, model_order)
            local_gaps_to_save[ref_id] = {"gaps": local_gaps, "model": model_used}
        elif mode == "online" and ref_id in gap_cache:
            local_gaps = gap_cache[ref_id]["gaps"]
            model_used = gap_cache[ref_id]["model"]
            print(f"      Local  -> Using cached analysis ({model_used})")
        else:
            local_gaps, model_used = "No local analysis available.", "skipped"

        # ── Online / scoring stage ───────────────────────────
        if mode in ("hybrid", "online"):
            print(f"      Online  -> {config.GEMINI_MODEL} ...", end="\r", flush=True)
            audit = online_refine(name, desc, local_gaps, evidence_joined)
            print(f"      Online  -> {config.GEMINI_MODEL} [OK]          ")
        else:
            audit = mock_score(local_gaps, evidence_joined)
            print(f"      Scoring -> offline rule-based [OK]")

        status = audit.get("status", "ERROR").upper()
        score  = audit.get("score",  0.0)
        icon   = {"COMPLIANT": "[PASS]",
                  "PARTIALLY COMPLIANT": "[PART]",
                  "NON-COMPLIANT": "[FAIL]"}.get(status, "[ERR ]")
        print(f"      Result  -> {icon}  Score: {score:.2f}  |  Model: {model_used}")

        results["findings"].append({
            "id":             ref_id,
            "name":           name,
            "status":         status,
            "score":          score,
            "local_model":    model_used,
            "gaps":           audit.get("gaps",           []),
            "recommendation": audit.get("recommendation", []),
            "rationale":      audit.get("rationale",      ""),
            "references":     audit.get("references",     []),
            "evidence":       evidence_texts
        })

    # ── Save Results & Cache ─────────────────────────────────────
    findings = results["findings"]
    c = sum(1 for f in findings if f["status"] == "COMPLIANT")
    p = sum(1 for f in findings if f["status"] == "PARTIALLY COMPLIANT")
    n = sum(1 for f in findings if f["status"] == "NON-COMPLIANT")
    avg = sum(f["score"] for f in findings) / total if total else 0

    results["metadata"].update({"compliant_count": c, "partial_count": p, "non_compliant_count": n})

    config.ensure_dirs()
    with open(config.RESULTS_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    if local_gaps_to_save:
         with open(config.LOCAL_GAPS_CACHE, "w", encoding="utf-8") as f:
             json.dump(local_gaps_to_save, f, indent=2)
         print(f"  [CACHE] Saved {len(local_gaps_to_save)} local analyses to cache.")

    print("\n  " + "=" * 56)
    print(f"  STAGE INSIGHT  |  {total} controls processed")
    print(f"  Compliant: {c}  |  Partial: {p}  |  Non-Compliant: {n}")
    print(f"  Avg Score: {avg:.2f}  |  Results -> {config.RESULTS_JSON_PATH}")
    print("  " + "=" * 56)

    return results


# ── CLI entry ────────────────────────────────────────────────────
if __name__ == "__main__":
    fw    = sys.argv[1] if len(sys.argv) > 1 else "iso-27001.yaml"
    model = sys.argv[2] if len(sys.argv) > 2 else config.DEFAULT_OLLAMA_MODEL
    mode  = sys.argv[3] if len(sys.argv) > 3 else "hybrid"

    alias = {"mistral": "mistral:latest", "phi3": "phi3:mini", "llama": "llama3.2:3b"}
    model = alias.get(model.lower(), model)
    
    run_audit(fw, mode, [model])
