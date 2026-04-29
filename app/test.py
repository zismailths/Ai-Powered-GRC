import yaml

# Load the PCI DSS YAML file
with open("pcidss-4.0.yaml", "r", encoding="utf-8") as f:
    pci_dss = yaml.safe_load(f)

def print_control(control, level=0):
    """Print a single control with essential information only"""
    indent = "  " * level
    ref_id = control.get('ref_id', '')
    name = control.get('name', '')
    
    # Format the output based on level
    if level == 0:
        # Top-level categories
        print(f"\n{name}")
        print(f"{indent}{'=' * len(name)}")
    elif level == 1:
        # Main requirements
        print(f"\n{indent}{ref_id}. {name}")
    else:
        # Sub-requirements and controls
        bullet = "  " * (level - 1) + "•"
        control_text = f"{indent}{bullet} {ref_id}"
        if name and level > 1:  # Add name for sub-requirements
            control_text += f" - {name}"
        print(control_text)
    
    # Only show description for assessable controls (level 3 and 4)
    if control.get('assessable') and control.get('description'):
        desc = control.get('description', '').strip()
        # Format description with proper indentation
        desc_lines = desc.split('\n')
        for line in desc_lines:
            if line.strip():
                if line.strip().startswith('•'):
                    print(f"{indent}    {line.strip()}")
                else:
                    print(f"{indent}    {line.strip()}")

def print_control_hierarchy(controls, parent_urn=None, level=0):
    """Print controls in their hierarchical structure"""
    
    # Find children of this parent
    children = []
    remaining = []
    
    for control in controls:
        control_parent = control.get('parent_urn')
        if (parent_urn is None and not control_parent) or control_parent == parent_urn:
            children.append(control)
        else:
            remaining.append(control)
    
    # Sort by ref_id for proper ordering (handle numeric and alphanumeric)
    def sort_key(control):
        ref = control.get('ref_id', '')
        # Convert to tuple of integers for numeric comparison where possible
        if ref and ref[0].isdigit():
            parts = ref.split('.')
            return [int(p) if p.isdigit() else p for p in parts]
        return ref
    
    children.sort(key=sort_key)
    
    # Print each child and its descendants
    for control in children:
        print_control(control, level)
        print_control_hierarchy(controls, control.get('urn'), level + 1)

def main():
    """Print only essential compliance controls in English"""
    
    try:
        controls = pci_dss['objects']['framework']['requirement_nodes']
        
        print("PCI DSS v4.0.1 - Compliance Controls")
        print("=" * 50)
        
        # Print all controls in hierarchy
        print_control_hierarchy(controls)
        
        # Print simple summary
        total = len(controls)
        assessable = sum(1 for c in controls if c.get('assessable') == True)
        
        print("\n" + "=" * 50)
        print(f"Summary: {assessable} assessable controls out of {total} total nodes")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
