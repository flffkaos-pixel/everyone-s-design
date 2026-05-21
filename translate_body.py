import re
import os
import time
import sys

from deep_translator import GoogleTranslator

COMPANIES_DIR = "companies"

PROTECTED_PATTERNS = [
    (r'\{[^}]+\}', 'TMPLVAR'),
    (r'#[0-9a-fA-F]{3,8}', 'HEXCODE'),
    (r'<[^>]+>', 'HTMLTAG'),
    (r'`[^`]+`', 'CODEBCK'),
]

def protect_text(text):
    placeholders = {}
    counter = [0]
    for pattern, prefix in PROTECTED_PATTERNS:
        def make_replacer(p, c):
            def replacer(m):
                c[0] += 1
                ph = f'___{p}_{c[0]}___'
                placeholders[ph] = m.group(0)
                return ph
            return replacer
        text = re.sub(pattern, make_replacer(prefix, counter), text)
    return text, placeholders

def restore_text(text, placeholders):
    for ph, original in placeholders.items():
        text = text.replace(ph, original)
    return text

def extract_inner_html(content, lang_code):
    pattern = rf'data-lang-body-{lang_code}[^>]*>(.*?)</div>'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        return match.group(1).strip()
    return None

def replace_inner_html(content, lang_code, new_html):
    pattern = rf'(data-lang-body-{lang_code}[^>]*>)(.*?)(</div>)'
    return re.sub(pattern, rf'\1{new_html}\3', content, count=1, flags=re.DOTALL)

def translate_chunk(text, target_lang, max_retries=2):
    t = GoogleTranslator(source='en', target=target_lang)
    for attempt in range(max_retries):
        try:
            result = t.translate(text)
            time.sleep(0.3)
            return result
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(2)
            else:
                raise e
    return text

def translate_text(text, target_lang):
    MAX_CHUNK = 4800
    if len(text) <= MAX_CHUNK:
        return translate_chunk(text, target_lang)
    
    chunks = []
    current = ""
    for s in re.split(r'(?<=[.!?])\s+', text):
        if len(current) + len(s) > MAX_CHUNK:
            if current:
                chunks.append(current)
            current = s
        else:
            current = (current + " " + s).strip() if current else s
    
    if current:
        chunks.append(current)
    
    results = []
    for i, chunk in enumerate(chunks):
        if len(chunk) > MAX_CHUNK:
            # Force-split oversized chunk
            sub_chunks = [chunk[j:j+MAX_CHUNK] for j in range(0, len(chunk), MAX_CHUNK)]
            for sub in sub_chunks:
                sys.stdout.write(f"\r    Sub-chunk ({len(sub)} chars)...")
                sys.stdout.flush()
                results.append(translate_chunk(sub, target_lang))
        else:
            sys.stdout.write(f"\r    Chunk {i+1}/{len(chunks)} ({len(chunk)} chars)...")
            sys.stdout.flush()
            results.append(translate_chunk(chunk, target_lang))
    print()
    return " ".join(results)

def process_file(filepath):
    filename = os.path.basename(filepath)
    print(f"\n[{filename}]")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    en_html = extract_inner_html(content, 'en')
    ko_html = extract_inner_html(content, 'ko')
    ja_html = extract_inner_html(content, 'ja')
    
    if not en_html:
        print("  SKIP: No English body")
        return None
    
    if ko_html and len(ko_html) > len(en_html) * 0.6:
        print(f"  SKIP: Korean already complete ({len(ko_html)} chars)")
        return None
    
    if ja_html and len(ja_html) > len(en_html) * 0.6:
        print(f"  SKIP: Japanese already complete ({len(ja_html)} chars)")
        return None
    
    en_clean = en_html.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"').replace('&#x27;', "'")
    
    protected, placeholders = protect_text(en_clean)
    
    try:
        print(f"  KO translate ({len(en_clean)} chars)...")
        ko_result = translate_text(protected, 'ko')
        ko_restored = restore_text(ko_result, placeholders)
        
        print(f"  JA translate ({len(en_clean)} chars)...")
        ja_result = translate_text(protected, 'ja')
        ja_restored = restore_text(ja_result, placeholders)
        
        content = replace_inner_html(content, 'ko', ko_restored)
        content = replace_inner_html(content, 'ja', ja_restored)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"  DONE: KO={len(ko_restored)} chars, JA={len(ja_restored)} chars")
        return True
        
    except Exception as e:
        print(f"  ERROR: {e}")
        return False

def main():
    target = sys.argv[1] if len(sys.argv) > 1 else None
    
    all_files = sorted([f for f in os.listdir(COMPANIES_DIR) if f.endswith('.html')])
    
    if target:
        files = [f for f in all_files if target.lower() in f.lower()]
        if not files:
            print(f"No files matching '{target}'")
            return
    else:
        files = all_files
    
    print(f"Processing {len(files)} file(s)...")
    
    success = fail = skip = 0
    for fname in files:
        filepath = os.path.join(COMPANIES_DIR, fname)
        result = process_file(filepath)
        if result is True:
            success += 1
        elif result is False:
            fail += 1
        else:
            skip += 1
    
    print(f"\n{'='*40}")
    print(f"Results: {success} OK, {fail} FAIL, {skip} SKIP")
    print(f"{'='*40}")

if __name__ == '__main__':
    main()
