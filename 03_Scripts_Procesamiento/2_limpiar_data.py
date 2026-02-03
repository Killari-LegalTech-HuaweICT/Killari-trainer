"""
2_limpiar_data.py

Lee 02_Registro_Excel/maestro_documentos_template.csv y crea una versión limpia
Escribe un archivo nuevo: maestro_documentos_limpio.csv

Ejecutar:
python 03_Scripts_Procesamiento\2_limpiar_data.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAESTRO = ROOT / '02_Registro_Excel' / 'maestro_documentos_template.csv'
OUT = ROOT / '02_Registro_Excel' / 'maestro_documentos_limpio.csv'


def clean_text(s: str) -> str:
    if not s:
        return ''
    # Quita encabezados o líneas comunes
    s = re.sub(r'Vistos los autos[\s\S]*?$', 'Vistos los autos', s, flags=re.IGNORECASE)
    # Normalizar saltos de línea y espacios
    s = re.sub(r'\n{2,}', '\n', s)
    s = re.sub(r'\s{2,}', ' ', s)
    return s.strip()


def main():
    if not MAESTRO.exists():
        print('No existe el archivo maestro:', MAESTRO)
        return
    with open(MAESTRO, 'r', encoding='utf-8') as f_in, open(OUT, 'w', newline='', encoding='utf-8') as f_out:
        reader = csv.DictReader(f_in)
        writer = csv.DictWriter(f_out, fieldnames=reader.fieldnames)
        writer.writeheader()
        for row in reader:
            row['Texto_Extraído (Raw)'] = clean_text(row.get('Texto_Extraído (Raw)', ''))
            writer.writerow(row)
    print('Archivo limpio creado en', OUT)


if __name__ == '__main__':
    main()
