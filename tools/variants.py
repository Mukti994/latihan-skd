"""Buat 3 aplikasi satu subtes (TWK, TIU, TKP) dari aplikasi SKD lengkap.

python3 tools/variants.py <folder aset lengkap> <folder keluaran>
Hasil: <keluaran>/twk, /tiu, /tkp — masing-masing index.html, data.json (dan im/ untuk TIU).
"""
import json, os, shutil, sys

src, out = sys.argv[1], sys.argv[2]
html = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
data = json.load(open(os.path.join(src, 'data.json'), encoding='utf-8'))
for kind in ('TWK', 'TIU', 'TKP'):
    d = os.path.join(out, kind.lower())
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    name = f'Latihan {kind}'
    h = html.replace('<html lang="id">', f'<html lang="id" data-only="{kind}">', 1)
    h = h.replace('<title>Ruang Latihan SKD</title>', f'<title>{name}</title>', 1)
    h = h.replace('</span>Ruang Latihan SKD</button>', f'</span>{name}</button>', 1)
    assert h.count(f'data-only="{kind}"') == 1 and f'<title>{name}</title>' in h and f'</span>{name}</button>' in h
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)
    topics = [t for t in data['topics'] if t['kind'] == kind]
    json.dump({'topics': topics}, open(os.path.join(d, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if any(t['type'] == 'img' for t in topics):
        os.makedirs(os.path.join(d, 'im'))
        for t in topics:
            if t['type'] == 'img':
                shutil.copytree(os.path.join(src, 'im', t['id']), os.path.join(d, 'im', t['id']))
    n = sum(len(t['questions']) for t in topics)
    files = sum(len(f) for _, _, f in os.walk(d))
    print(f'{kind}: {len(topics)} topik, {n} soal, {files} file')
