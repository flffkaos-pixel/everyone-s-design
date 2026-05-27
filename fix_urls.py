import re

fixes = {
    'linear.app.html': ('linear.app.com', 'linear.app'),
    'mistral.ai.html': ('mistral.ai.com', 'mistral.ai'),
    'opencode.ai.html': ('opencode.ai.com', 'opencode.ai'),
    'together.ai.html': ('together.ai.com', 'together.ai'),
}

for fname, (old_domain, new_domain) in fixes.items():
    fpath = 'companies/' + fname
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    old_url = 'https://' + old_domain
    new_url = 'https://' + new_domain
    
    content_fixed = content.replace('"url": "' + old_url + '"', '"url": "' + new_url + '"')
    content_fixed = content_fixed.replace('href="' + old_url + '"', 'href="' + new_url + '"')
    
    if content_fixed != content:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content_fixed)
        print(f'FIXED {fname}: {old_url} -> {new_url}')
    else:
        print(f'NO CHANGE: {fname}')

print('\nDone!')
