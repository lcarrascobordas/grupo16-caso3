"""Descarga los PDF del corpus a rag/corpus/ a partir de manifiesto.csv (columnas fichero y url)."""
import csv, os, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
DESTINO = os.path.join(AQUI, 'corpus')
os.makedirs(DESTINO, exist_ok=True)
with open(os.path.join(AQUI, 'manifiesto.csv'), encoding='utf-8-sig') as fh:
    for fila in csv.DictReader(fh):
        ruta = os.path.join(DESTINO, fila['fichero'])
        if os.path.exists(ruta):
            continue
        print('Descargando', fila['doc_id'], fila['url'])
        peticion = urllib.request.Request(fila['url'], headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(peticion, timeout=60) as r, open(ruta, 'wb') as out:
            out.write(r.read())
print('Corpus en', DESTINO)
