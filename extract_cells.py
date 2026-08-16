import json

notebook_path = r'c:\Code Generator\Place_Promotion_Analytics\Place_Promotion_Analytics.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

skip_keywords = ['Fernet', 'filekey.key', 'decrypt', 'fernet']

code_cells = []
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        source = cell.get('source', '')
        if isinstance(source, list):
            source_str = ''.join(source)
        else:
            source_str = str(source)
        
        if any(kw in source_str for kw in skip_keywords):
            continue
            
        code_cells.append(source_str)

print('=====CELL=====\n'.join(code_cells))
