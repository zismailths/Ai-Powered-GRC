import os​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌

# Base Directories
APP_DIR    = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR   = os.path.abspath(os.path.join(APP_DIR, ".."))
DATA_DIR   = os.path.join(ROOT_DIR, "data")
STAGE_DIR  = os.path.join(DATA_DIR, "stage")
OUTPUT_DIR = os.path.join(DATA_DIR, "output")
DB_DIR     = os.path.join(ROOT_DIR, "database")

# Models
EMBEDDING_MODEL_PATH = os.path.join(ROOT_DIR, "models", "all-mpnet-base-v2")
OLLAMA_BASE_URL      = "http://127.0.0.1:11434"
DEFAULT_OLLAMA_MODEL = "phi3:mini"
GEMINI_MODEL         = "gemini-2.0-flash"

# File Paths
CHROMA_DB_PATH       = os.path.join(DB_DIR, "chroma_db")
POLICY_INPUT_PATH    = os.path.join(DATA_DIR, "input", "sample policy.pdf")
STRUCTURED_JSON_PATH = os.path.join(STAGE_DIR, "single_policy.json")
RESULTS_JSON_PATH    = os.path.join(OUTPUT_DIR, "gap_analysis_results.json")
LOCAL_GAPS_CACHE     = os.path.join(STAGE_DIR, "local_gaps_cache.json")
UI_DATA_JS_PATH      = os.path.join(ROOT_DIR, "ui", "data.js")

# RAG Parameters
CHUNK_SIZE    = 150
CHUNK_OVERLAP = 30
TOP_N_RESULTS = 5

def ensure_dirs():
    """Ensures all required directories exist."""
    for d in [STAGE_DIR, OUTPUT_DIR, DB_DIR]:
        os.makedirs(d, exist_ok=True)
