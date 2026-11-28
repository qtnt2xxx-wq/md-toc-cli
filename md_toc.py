import re
import sys
import os

def slugify(text):
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    return text

def generate_toc(filepath):
    if not os.path.exists(filepath):
        print(f"Error: File {filepath} not found.")
        return []
    
    toc = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            match = re.match(r'^(#{1,6})\s+(.*)$', line.strip())
            if match:
                hashes, title = match.groups()
                level = len(hashes)
                slug = slugify(title)
                indent = '  ' * (level - 1)
                toc.append(f"{indent}- [{title}](#{slug})")
    return toc

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 md_toc.py <markdown_file>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    items = generate_toc(file_path)
    print("## Table of Contents\n")
    for item in items:
        print(item)
