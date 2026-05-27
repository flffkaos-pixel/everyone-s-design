import re, json

for fname in ['renault', 'replicate', 'resend', 'revolut']:
    fpath = f'companies/{fname}.html'
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL)
    if m:
        raw = m.group(1)
        print(f'{fname}: JSON-LD found, len={len(raw)}')
        try:
            data = json.loads(raw)
            print(f'  publisher: {data.get("publisher", {}).get("name")} -> {data.get("publisher", {}).get("url")}')
            # Try second JSON-LD block if no publisher
            m2 = re.search(r'<script type="application/ld\+json">(.*?)</script>', content[m.end():], re.DOTALL)
            if m2:
                data2 = json.loads(m2.group(1))
                print(f'  2nd block publisher: {data2.get("publisher", {}).get("name")} -> {data2.get("publisher", {}).get("url")}')
        except json.JSONDecodeError as e:
            print(f'  PARSE ERROR: {e}')
            print(f'  Raw near error: {raw[max(0,e.pos-50):e.pos+50]}')
    else:
        print(f'{fname}: NO JSON-LD')
    print()
