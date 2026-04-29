import json​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌
import os

# Import centralized config
try:
    from . import config
except ImportError:
    import config

def export():
    try:
        results_path = config.RESULTS_JSON_PATH
        ui_data_path  = config.UI_DATA_JS_PATH

        if not os.path.exists(results_path):
            print(f"Error: Results file not found at {results_path}")
            return

        with open(results_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        js_content = f"window.auditData = {json.dumps(data, indent=2)};"
        
        # Ensure UI directory exists (though it should)
        os.makedirs(os.path.dirname(ui_data_path), exist_ok=True)
        
        with open(ui_data_path, "w", encoding="utf-8") as f:
            f.write(js_content)
        
        print(f"Successfully exported results to {ui_data_path} for dashboard viewing.")
    except Exception as e:
        print(f"Error exporting data: {e}")

if __name__ == "__main__":
    export()
