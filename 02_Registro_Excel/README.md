La carpeta principal para tu trabajo manual con Excel.

Archivo principal:
- maestro_documentos.xlsx (o usa el CSV de ejemplo maestro_documentos_template.csv)

Columnas recomendadas:
ID_Archivo | Nombre_Archivo | Tipo_Documento | Delito_Asociado | Texto_Extraído (Raw) | Etiqueta_Entidad (NER) | Calidad_Data

Procedimiento:
1. Descarga PDFs a 01_Fuentes_Originales
2. Ejecuta 03_Scripts_Procesamiento/1_extraer_texto.py
3. Abre y cura el archivo CSV/XLSX en 02_Registro_Excel
4. Ejecuta 03_Scripts_Procesamiento/2_limpiar_data.py
5. Ejecuta 03_Scripts_Procesamiento/3_formato_huawei.py
