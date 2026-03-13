import os
import re
def clean_python_file(filepath):
    print(f"Cleaning {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    new_lines = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('#'):
            continue
        if not stripped:
            continue
        new_lines.append(line)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
for root, dirs, files in os.walk('.'):
    if 'venv' in root or '.git' in root or '.gemini' in root:
        continue
    for file in files:
        if file.endswith('.py'):
            clean_python_file(os.path.join(root, file))
print("Cleanup complete.")
