"""Kira semula bilangan projek daripada kad projek dalam setiap page, betulkan angka yang salah."""
import glob, os, re, subprocess

CARD = re.compile(r'<article class="card[^"$]*"[^>]*>.*?</article>', re.S)

def harga(card):
    m = re.search(r'RM([\dx]+),([\dx]{3})', re.sub(r'<[^>]+>', ' ', card))
    return int((m.group(1) + m.group(2)).replace('x', '0'))

def set_num(s, before, after, n):
    return re.sub(f'({before})\\d+({after})', lambda m: f'{m[1]}{n}{m[2]}', s)

def betulkan(path, s):
    cards = CARD.findall(s)
    n = len(cards)
    if not n:
        return s
    if path == 'index.html':
        for b in range(1, 5):
            k = len(re.findall(f'<article class="card b{b}"', s))
            s = set_num(s, f'<p class="fnote f{b}">(?:(?!</p>).)*?\\(', r' projek\)', k)
        return s
    if path.startswith('rumah-ikut-kawasan'):
        s = set_num(s, 'Ada ', ' projek di ', n)
        for m in re.finditer(r'href="#([a-z-]+)"[^>]*>[^<]*\(\d+\)<', s):
            sec = re.search(f'id="{m[1]}"(.*?)(?=<h2|</main>)', s, re.S)
            k = len(CARD.findall(sec[1])) if sec else 0
            if k:
                s = set_num(s, f'href="#{m[1]}"[^>]*>[^<]*\\(', r'\)<', k)
        return s
    for before, after in [('Senarai ', ' projek'), ('Ada ', ' projek'), ('daripada ', ' projek'),
                          (r'Kuantan 20\d\d: ', ' Projek'), ('content="', ' projek rumah baru di')]:
        s = set_num(s, before, after, n)
    teks = [re.sub(r'<[^>]+>', ' ', c) for c in cards]
    s = set_num(s, 'Sebanyak ', ' projek bermula bawah RM300,000', sum(harga(c) < 300000 for c in cards))
    s = set_num(s, 'dan ', ' projek ada 4 bilik', sum('4 Bilik' in t for t in teks))
    s = set_num(s, '<p>', r' daripada \d+ projek disenaraikan sebagai freehold', sum('Freehold' in t for t in teks))
    s = set_num(s, 'Dalam senarai ini, ', ' projek Open Title', sum('Open Title' in t for t in teks))
    s = set_num(s, 'projek Open Title dan ', ' projek Rezab Melayu', sum('Rezab Melayu' in t for t in teks))
    return s

for path in glob.glob('**/*.html', recursive=True):
    lama = open(path, encoding='utf-8', newline='').read()
    baru = betulkan(path, lama)
    if baru != lama:
        open(path, 'w', encoding='utf-8', newline='').write(baru)
        print('Dibetulkan:', path)


def tarikh(fail):
    env = dict(os.environ, TZ='Asia/Kuala_Lumpur')
    kotor = subprocess.run(['git', 'status', '--porcelain', '--', fail], capture_output=True, text=True).stdout.strip()
    arahan = ['date', '+%F'] if kotor else ['git', 'log', '-1', '--date=format-local:%Y-%m-%d', '--format=%cd', '--', fail]
    return subprocess.run(arahan, capture_output=True, text=True, env=env).stdout.strip()

# Kemas kini <lastmod> dalam sitemap supaya Google tahu page mana yang berubah
def lastmod(m):
    path = m[1]
    fail = path + 'index.html' if path == '' or path.endswith('/') else path
    d = tarikh(fail) if os.path.exists(fail) else ''
    if not d:
        return m[0]
    return f'<loc>https://propertykuantan.com/{path}</loc><lastmod>{d}</lastmod>'

lama = open('sitemap.xml', encoding='utf-8', newline='').read()
baru = re.sub(r'<loc>https://propertykuantan\.com/([^<]*)</loc>(?:<lastmod>[^<]*</lastmod>)?', lastmod, lama)
if baru != lama:
    open('sitemap.xml', 'w', encoding='utf-8', newline='').write(baru)
    print('Dibetulkan: sitemap.xml')
