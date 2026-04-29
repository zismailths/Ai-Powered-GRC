from google import genai
import time
import sys

# Initialize client (reads GEMINI_API_KEY from environment)
client = genai.Client()

# Get all models that support generateContent
print("Fetching list of available models...\n")
all_models = []
for model in client.models.list():
    if "generateContent" in model.supported_actions:
        all_models.append(model.name)  # e.g., "models/gemini-2.5-flash"

print(f"Found {len(all_models)} models that support generateContent.\n")
print("Testing each with a simple prompt ('Say OK')...\n")

working = []
failed = []
quota_exhausted = []

for full_name in all_models:
    # Remove 'models/' prefix for cleaner display
    display_name = full_name.replace("models/", "")
    
    try:
        response = client.models.generate_content(
            model=full_name,
            contents="Say 'OK'"
        )
        # Success
        if response.text and "OK" in response.text:
            print(f"[OK] {display_name:45} -> works")
            working.append(display_name)
        else:
            # Unexpected response but still works
            print(f"[WARN] {display_name:45} -> responded: {response.text[:30]}")
            working.append(display_name)
    except Exception as e:
        err = str(e)
        if "429" in err or "quota" in err.lower() or "RESOURCE_EXHAUSTED" in err:
            print(f"[QUOTA] {display_name:45} -> QUOTA EXHAUSTED")
            quota_exhausted.append(display_name)
        elif "404" in err or "not found" in err.lower():
            print(f"[ERROR] {display_name:45} -> {err[:60]}")
            failed.append(display_name)
        else:
            print(f"[ERROR] {display_name:45} -> {err[:60]}")
            failed.append(display_name)
    time.sleep(0.2)  # tiny delay to avoid hitting rate limits

print("\n" + "="*80)
print("SUMMARY")
print("="*80)
print(f"\n[OK] WORKING models ({len(working)}):")
for m in working[:20]:  # show first 20
    print(f"   • {m}")
if len(working) > 20:
    print(f"   ... and {len(working)-20} more")

print(f"\n[QUOTA] QUOTA EXHAUSTED ({len(quota_exhausted)}):")
for m in quota_exhausted[:10]:
    print(f"   • {m}")
if len(quota_exhausted) > 10:
    print(f"   ... and {len(quota_exhausted)-10} more")

print(f"\n[ERROR] FAILED / NOT FOUND ({len(failed)}):")
for m in failed[:10]:
    print(f"   • {m}")
if len(failed) > 10:
    print(f"   ... and {len(failed)-10} more")

print("\n[REC] RECOMMENDATION:")
print("   Use one of the working models with available quota, e.g.:")
print("   - gemini-2.5-flash-lite (fast, good free tier)")
print("   - gemini-3-flash-preview (newer, may have higher limits)")
print("   - gemma-3-27b-it (very high RPM, but lower token limit)")
