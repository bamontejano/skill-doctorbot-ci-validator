import argparse
import sys
import os
import yaml

def validate_yaml(file_path):
    """
    Check if a file is a valid YAML.
    """
    try:
        with open(file_path, 'r') as f:
            yaml.safe_load(f)
        print(f"✅ Valid YAML: {file_path}")
        return True
    except yaml.YAMLError as exc:
        print(f"❌ Invalid YAML in {file_path}: {exc}")
        return False
    except Exception as e:
        print(f"❌ Error reading {file_path}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Generic YAML validator for CI.")
    parser.add_argument("path", help="Path to a YAML file or directory")
    args = parser.parse_args()

    success_count = 0
    fail_count = 0

    if os.path.isfile(args.path):
        if validate_yaml(args.path):
            success_count += 1
        else:
            fail_count += 1
    elif os.path.isdir(args.path):
        for root, _, files in os.walk(args.path):
            for file in files:
                if file.endswith((".yaml", ".yml")):
                    full_path = os.path.join(root, file)
                    if validate_yaml(full_path):
                        success_count += 1
                    else:
                        fail_count += 1
    else:
        print(f"Path not found: {args.path}")
        sys.exit(1)

    print("-" * 30)
    print(f"Summary: {success_count} passed, {fail_count} failed")
    
    if fail_count > 0:
        sys.exit(1)
    
    sys.exit(0)

if __name__ == "__main__":
    main()
