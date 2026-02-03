"""
3_formato_huawei.py

Convierte el CSV limpio en JSONL listo para entrenamiento en Huawei ModelArts / MindSpore.
Salida: 04_Data_Procesada/dataset_final/entrenamiento_v1.jsonl

Formato por defecto: cada línea JSON tiene {"text":..., "meta": {...}}

Ejecutar:
python 03_Scripts_Procesamiento\3_formato_huawei.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IN_CSV = ROOT / '02_Registro_Excel' / 'maestro_documentos_limpio.csv'
OUT = ROOT / '04_Data_Procesada' / 'dataset_final' / 'entrenamiento_v1.jsonl'
OUT.parent.mkdir(parents=True, exist_ok=True)


def row_to_jsonl(row: dict) -> dict:
    return {
        'text': row.get('Texto_Extraído (Raw)', '')[:100000],  # recortar textos muy largos
        'meta': {
            'ID_Archivo': row.get('ID_Archivo'),
            'Nombre_Archivo': row.get('Nombre_Archivo'),
            'Tipo_Documento': row.get('Tipo_Documento'),
            'Delito_Asociado': row.get('Delito_Asociado'),
            'Calidad_Data': row.get('Calidad_Data')
        }
    }


def main():
    if not IN_CSV.exists():
        print('No existe CSV limpio en', IN_CSV)
        return
    with open(IN_CSV, 'r', encoding='utf-8') as f_in, open(OUT, 'w', encoding='utf-8') as f_out:
        reader = csv.DictReader(f_in)
        for row in reader:
            obj = row_to_jsonl(row)
            f_out.write(json.dumps(obj, ensure_ascii=False) + '\n')
    print('JSONL creado en', OUT)


if __name__ == '__main__':
    main()
