import re, json, glob

# file -> correct URL
CORRECT = {
    'bmw-m': 'https://m.bmw.com',
    'claude': 'https://claude.ai',
    'composio': 'https://composio.dev',
    'cursor': 'https://cursor.com',
    'expo': 'https://expo.dev',
    'linear.app': 'https://linear.app',
    'minimax': 'https://minimax.io',
    'mistral.ai': 'https://mistral.ai',
    'opencode.ai': 'https://opencode.ai',
    'sentry': 'https://sentry.io',
    'together.ai': 'https://together.ai',
    'voltagent': 'https://voltagent.ai',
    'warp': 'https://warp.dev',
    'x.ai': 'https://x.ai',
}

count = 0
for fname_key, correct_url in CORRECT.items():
    fpath = f'companies/{fname_key}.html'
    try:
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
    except:
        print(f'NOT FOUND: {fpath}')
        continue
    
    # Extract current URL from JSON-LD publisher.url
    current_url = ''
    for m in re.finditer(r'"url"\s*:\s*"([^"]+)"', content):
        u = m.group(1)
        if u.startswith('http') and 'everyonesdesign' not in u and 'github.com' not in u and 'schema.org' not in u:
            current_url = u
            break
    
    if not current_url:
        print(f'NO URL: {fpath}')
        continue
    
    if current_url == correct_url:
        print(f'OK: {fname_key:15s} {current_url}')
        continue
    
    # Fix in JSON-LD
    content = content.replace(f'"url": "{current_url}"', f'"url": "{correct_url}"')
    content = content.replace(f'"url":"{current_url}"', f'"url":"{correct_url}"')
    # Fix in <a> tag
    content = content.replace(f'href="{current_url}"', f'href="{correct_url}"')
    
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f'FIXED: {fname_key:15s} {current_url} -> {correct_url}')
    count += 1

print(f'\nTotal fixed: {count}')
