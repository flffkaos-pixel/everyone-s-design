import re, os, glob

GA_SCRIPT = '''<script async src="https://www.googletagmanager.com/gtag/js?id=G-HR5F82LKBW"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-HR5F82LKBW');
</script>'''

pattern = re.compile(r'(<meta name="naver-site-verification"[^>]+>)(\s*<script[^>]*adsbygoogle[^>]*></script>)')

files = glob.glob('companies/*.html')
for fpath in sorted(files):
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'G-HR5F82LKBW' in content:
        print(f'SKIP (already has GA): {fpath}')
        continue
    
    new_content = pattern.sub(r'\1' + '\n' + GA_SCRIPT + '\n' + r'\2', content)
    
    if new_content != content:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'ADDED GA: {fpath}')
    else:
        print(f'NO MATCH: {fpath}')

print('\nDone!')
