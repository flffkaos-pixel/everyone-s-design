import re, json, glob

for fpath in sorted(glob.glob('companies/*.html')):
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'class="preview-link"' in content:
        continue
    
    # Try to extract company URL from JSON-LD
    url = ''
    company = ''
    
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL):
        raw = m.group(1).strip()
        if not raw:
            continue
        # Clean control characters that break JSON parsing
        cleaned = re.sub(r'[\x00-\x1f]', '', raw)
        try:
            data = json.loads(cleaned)
        except:
            # Try extracting URL directly with regex
            u = re.search(r'"publisher"\s*:\s*\{[^}]*"url"\s*:\s*"([^"]+)"', cleaned)
            if u:
                url = u.group(1)
            n = re.search(r'"publisher"\s*:\s*\{[^}]*"name"\s*:\s*"([^"]+)"', cleaned)
            if n:
                company = n.group(1)
            break
        
        pub = data.get('publisher', {})
        if pub.get('url'):
            url = pub['url']
            company = pub.get('name', '')
            break
    
    if not url:
        print(f'SKIP (no url): {fpath}')
        continue
    
    if not company:
        company = fpath.replace('companies\\', '').replace('.html', '')
    
    # Wrap the preview-wrap div with an <a> tag
    new_content = content.replace(
        '<div class="preview-wrap">',
        f'<a href="{url}" target="_blank" rel="noopener noreferrer" style="display:block;border-radius:14px;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s" onmouseover="this.style.transform=\'scale(1.01)\';this.style.boxShadow=\'0 4px 24px rgba(0,0,0,0.12)\'" onmouseout="this.style.transform=\'scale(1)\';this.style.boxShadow=\'none\'"><div class="preview-wrap">',
        1
    )
    
    new_content = new_content.replace('</section>', '</a></section>', 1)
    
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f'LINKED {company} -> {url}')

print('\nDone!')
