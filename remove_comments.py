import os
import re
def clean_python_file(filepath):
    print(f"Cleaning {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    new_lines = []
    in_docstring = False
    docstring_char = ''
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('\"\"\"') or stripped.startswith("'''"):
            if not in_docstring:
                in_docstring = True
                docstring_char = stripped[:3]
                if stripped.endswith(docstring_char) and len(stripped) > 3:
                    in_docstring = False # single line docstring
            else:
                if stripped.endswith(docstring_char):
                    in_docstring = False
            continue
        if in_docstring:
            continue
        if stripped.startswith('#'):
            continue
        if stripped != '':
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
