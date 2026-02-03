"""
generar_plantilla_excel.py

Genera un archivo Excel de ejemplo (maestro_documentos.xlsx) con las columnas recomendadas.
Dependencia: openpyxl (pip install openpyxl)

Ejecutar:
python 03_Scripts_Procesamiento\generar_plantilla_excel.py
"""
from pathlib import Path
try:
    from openpyxl import Workbook
except Exception:
    Workbook = None

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '02_Registro_Excel' / 'maestro_documentos.xlsx'

HEADERS = ['ID_Archivo','Nombre_Archivo','Tipo_Documento','Delito_Asociado','Texto_Extraído (Raw)','Etiqueta_Entidad (NER)','Calidad_Data']


def main():
    if Workbook is None:
        raise RuntimeError('openpyxl no instalado. Ejecuta: pip install openpyxl')
    wb = Workbook()
    ws = wb.active
    ws.title = 'maestro'
    ws.append(HEADERS)
    wb.save(OUT)
    print('Plantilla creada en', OUT)


if __name__ == '__main__':
    main()
