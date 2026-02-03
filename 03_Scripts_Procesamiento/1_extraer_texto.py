"""
1_extraer_texto.py

Script simple para extraer texto de PDFs en:
01_Fuentes_Originales/*

Guarda los .txt en 04_Data_Procesada/txt_limpios
Y añade (o crea) filas en 02_Registro_Excel/maestro_documentos_template.csv

Dependencias: PyPDF2 (pip install PyPDF2)
Ejecutar (Windows cmd):
python 03_Scripts_Procesamiento\1_extraer_texto.py
"""
import os
import csv
from pathlib import Path
try:
    from PyPDF2 import PdfReader
except Exception:
    PdfReader = None

ROOT = Path(__file__).resolve().parents[1]
FUENTES = ROOT / '01_Fuentes_Originales'
TXT_OUT = ROOT / '04_Data_Procesada' / 'txt_limpios'
MAESTRO = ROOT / '02_Registro_Excel' / 'maestro_documentos_template.csv'

TXT_OUT.mkdir(parents=True, exist_ok=True)


def extract_pdf_text(path: Path) -> str:
    if PdfReader is None:
        raise RuntimeError('PyPDF2 no está instalado. Ejecuta: pip install PyPDF2')
    reader = PdfReader(str(path))
    text = []
    for p in reader.pages:
        text.append(p.extract_text() or '')
    return '\n'.join(text)


def append_to_maestro(row: dict):
    exists = MAESTRO.exists()
    with open(MAESTRO, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['ID_Archivo','Nombre_Archivo','Tipo_Documento','Delito_Asociado','Texto_Extraído (Raw)','Etiqueta_Entidad (NER)','Calidad_Data'])
        if not exists:
            writer.writeheader()
        writer.writerow(row)


def main():
    # Busca PDFs recursivamente
    pdfs = list(FUENTES.rglob('*.pdf'))
    if not pdfs:
        print('No se encontraron PDFs en', FUENTES)
        return
    next_id = 1
    # Si maestro existe, calcula next_id
    if MAESTRO.exists():
        with open(MAESTRO, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    next_id += 1
    for p in pdfs:
        try:
            text = extract_pdf_text(p)
        except Exception as e:
            print(f'ERROR extrayendo {p}:', e)
            continue
        txt_path = TXT_OUT / (p.stem + '.txt')
        with open(txt_path, 'w', encoding='utf-8') as t:
            t.write(text)
        row = {
            'ID_Archivo': f'{next_id:03d}',
            'Nombre_Archivo': p.name,
            'Tipo_Documento': 'PDF',
            'Delito_Asociado': '',
            'Texto_Extraído (Raw)': text,
            'Etiqueta_Entidad (NER)': '',
            'Calidad_Data': 'Sin revisar'
        }
        append_to_maestro(row)
        print('Procesado:', p.name)
        next_id += 1


if __name__ == '__main__':
    main()
