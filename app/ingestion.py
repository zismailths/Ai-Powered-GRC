import os​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌
import json
import re
from pathlib import Path
from docx import Document
from pdfminer.high_level import extract_text as extract_pdf_text

# Import centralized config
try:
    from . import config
except ImportError:
    import config

# ----- Cleaning function -----
def clean_text(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)

# ----- File parsers -----
def parse_pdf(file_path):
    text = extract_pdf_text(file_path)
    return clean_text(text)

def parse_docx(file_path):
    doc = Document(file_path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return clean_text(text)

def parse_txt(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    return clean_text(text)

# ----- Section splitting -----
def split_sections(text):
    """
    Smarter section splitting: 
    1. Looks for known policy keywords.
    2. Falls back to structural splits (double newlines + title casing).
    """
    keywords = [
        "Information Security Policy",
        "Data Protection & Privacy Policy",
        "Payment Processing Security Policy",
        "Healthcare Data Protection Policy",
        "Vendor Risk Management Policy",
        "Incident Response Policy",
        "Access Control Policy"
    ]

    sections = []
    lines = text.split("\n")
    
    current_title = "Introduction"
    current_buffer = []

    # Pattern for "Xxxx Policy" or "Section X: Xxxx"
    section_pattern = re.compile(r'^([A-Z][A-Za-z0-9 &]+Policy)$|^Section \d+[:.]?\s*(.*)', re.IGNORECASE)

    for line in lines:
        stripped = line.strip()
        if not stripped: continue

        # Check for explicit keywords or regex match
        keyword_match = next((k for k in keywords if k.lower() in stripped.lower()), None)
        regex_match = section_pattern.match(stripped)

        if keyword_match or regex_match:
            # Save previous section
            if current_buffer:
                sections.append({
                    "title": current_title,
                    "content": "\n".join(current_buffer)
                })
            
            # Start new section
            if keyword_match:
                current_title = keyword_match
            else:
                # Use the captured group from regex
                groups = regex_match.groups()
                current_title = groups[0] or groups[1] or stripped
            
            current_buffer = []
        else:
            current_buffer.append(stripped)

    # Final section
    if current_buffer:
        sections.append({
            "title": current_title,
            "content": "\n".join(current_buffer)
        })
    
    # Final Fallback: If only one massive section, split by double-newlines
    if len(sections) <= 1 and len(text) > 1000:
        sections = []
        parts = re.split(r'\n\s*\n', text)
        for i, p in enumerate(parts):
            if len(p.strip()) > 50:
                sections.append({"title": f"Section {i+1}", "content": p.strip()})

    return sections

# ----- Main ingestion function -----
def ingest_document(file_path):
    ext = Path(file_path).suffix.lower()
    if ext == '.pdf':
        text = parse_pdf(file_path)
    elif ext == '.docx':
        text = parse_docx(file_path)
    elif ext == '.txt':
        text = parse_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

    structured_sections = split_sections(text)
    return {
        "document_name": Path(file_path).name,
        "sections": structured_sections
    }

# ----- Run as script -----
if __name__ == "__main__":
    config.ensure_dirs()
    file_path = config.POLICY_INPUT_PATH

    if not os.path.exists(file_path):
        print(f"[ERROR] File not found: {file_path}")
    else:
        structured_doc = ingest_document(file_path)

        print("\n[Audit Prep] Document Structure Detected:")
        print(f"  Extracted {len(structured_doc['sections'])} sections.")

        with open(config.STRUCTURED_JSON_PATH, "w", encoding="utf-8") as f:
            json.dump(structured_doc, f, indent=2, ensure_ascii=False)

        print(f"\n[STAGE INSIGHT] Ingestion Successful -> {config.STRUCTURED_JSON_PATH}")
