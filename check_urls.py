import re, json, glob

for fpath in sorted(glob.glob('companies/*.html')):
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    url = ''
    for m in re.finditer(r'"url"\s*:\s*"([^"]+)"', content):
        u = m.group(1)
        if u.startswith('http') and 'everyonesdesign' not in u and 'github.com' not in u:
            url = u
            break
    
    name = fpath.replace('companies\\', '').replace('.html', '')
    print(f'{name:20s} -> {url}')
