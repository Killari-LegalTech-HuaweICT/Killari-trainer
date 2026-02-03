***

# ⚖️ Killari-Trainer: Flujo de Entrenamiento de IA

Este repositorio contiene las herramientas necesarias para procesar documentos legales peruanos (Sentencias, Actas, Expedientes) y prepararlos para el entrenamiento de los modelos de IA de **Killari** en **Huawei ModelArts**.

El objetivo es mantener un flujo de trabajo **No-Code**, donde la gestión y curación de datos se realiza principalmente desde **Excel**.

---

## 📂 Estructura del Proyecto

Antes de empezar, asegúrate de que tus carpetas estén organizadas así:

```text
Killari-Trainer/
├── 01_Fuentes_Originales/    <-- (ENTRADA) Aquí pegas tus PDFs nuevos.
├── 02_Registro_Excel/        <-- (CONTROL) Aquí editas la data manualmente.
├── 03_Scripts_Procesamiento/ <-- (MOTORES) Scripts que hacen el trabajo sucio.
└── 04_Data_Procesada/        <-- (SALIDA) Aquí aparecen los archivos para Huawei Cloud.
```

---

## 🚀 Flujo de Trabajo (Paso a Paso)

Sigue estos 4 pasos para añadir nuevo conocimiento a la IA.

### 1. Ingesta de Documentos (Carga)
*   **Acción:** Descarga los expedientes, sentencias o normas legales.
*   **Destino:** Copia los archivos PDF dentro de la carpeta `01_Fuentes_Originales`.
*   **Nota:** Procura que los nombres de archivo no tengan espacios ni tildes.
    *   ❌ `Sentencia Juan Pérez.pdf`
    *   ✅ `sentencia_juan_perez_001.pdf`

### Fuentes recomendadas
Aquí algunas páginas oficiales donde puedes descargar sentencias, expedientes y jurisprudencia:

- **SPJ (Sistema de Publicidad de la Información Judicial)** — portal oficial del Poder Judicial para consultar expedientes y actuaciones públicas. (Ej: https://spij.pj.gob.pe)
- **Jurisprudencia del PJ** — buscador de jurisprudencia del Poder Judicial: https://jurisprudencia.pj.gob.pe

Nota: Respeta las condiciones de uso de cada portal y evita descargar masivamente si no está permitido. Si necesitas automatizar descargas, revisa primero las políticas del sitio y los límites de uso.

### 2. Extracción Automática (OCR & Texto)
Ejecutamos el script para convertir los PDFs en texto editable dentro de nuestro Excel.

*   **Comando:**
    ```bash
    python 03_Scripts_Procesamiento/1_extraer_texto.py
    ```
*   **¿Qué sucede?**
    *   El script lee todos los PDFs nuevos en `01_Fuentes_Originales`.
    *   Actualiza el archivo `02_Registro_Excel/maestro_documentos.xlsx`.
    *   Si el PDF es una imagen escaneada, el script aplicará OCR automáticamente.

### 3. Curación y Etiquetado (Tu Trabajo Principal) 🧠
Aquí es donde le damos inteligencia al modelo. No necesitas programar, solo editar Excel.

*   **Acción:** Abre el archivo `02_Registro_Excel/maestro_documentos.xlsx`.
*   **Columnas a rellenar:**
    *   **`Tipo_Documento`**: Define qué es (Ej: *Acta de Intervención, Sentencia Casatoria, Pericia Psicológica*).
    *   **`Delito_Asociado`**: (Ej: *Lavado de Activos, Feminicidio, Hurto Agravado*).
    *   **`Texto_Limpio`**: Revisa la columna donde se extrajo el texto. Si ves basura (símbolos raros, encabezados repetidos), bórralos aquí.
    *   **`Calidad`**: Marca como "Alta" o "Baja". (Los scripts ignorarán los de calidad "Baja").
*   **Importante:** ¡No cambies los nombres de las columnas (encabezados) del Excel!

### 4. Generación de Dataset para Huawei
Una vez que el Excel está limpio y guardado, convertimos esos datos al formato que exige Huawei ModelArts (JSONL o MindRecord).

*   **Comando:**
    ```bash
    python 03_Scripts_Procesamiento/3_formato_huawei.py
    ```
*   **Resultado:**
    *   Ve a la carpeta `04_Data_Procesada`.
    *   Encontrarás un archivo nuevo (ej: `killari_training_v1.jsonl`).
    *   Este es el archivo que debes subir a **Huawei Cloud OBS**.

---

## 🛠️ Configuración Inicial (Solo la primera vez)

Si es la primera vez que descargas este proyecto en tu computadora:

1.  **Instalar Python:** Asegúrate de tener Python instalado.
2.  **Instalar dependencias:** Abre una terminal en la carpeta del proyecto y ejecuta:
    ```bash
    pip install -r requirements.txt
    ```
    *(Esto instalará las librerías necesarias para leer PDFs y Excel).*

---

## ⚠️ Reglas de Oro

1.  **Nunca edites archivos en `04_Data_Procesada` manualmente.** Esa carpeta se borra y se crea de nuevo cada vez que corres los scripts. Si quieres corregir un texto, hazlo en el **Excel**.
2.  **Anonimización:** Si estás usando expedientes reales para pruebas, asegúrate de correr el script de anonimización (o hacerlo en el Excel) antes de subir la data a la nube pública, para proteger identidades sensibles según la Ley de Protección de Datos Personales.
3.  **Backups:** El archivo `maestro_documentos.xlsx` es el corazón de tu dataset. Haz copias de seguridad regularmente.

---

> **Killari Team** - *Innovación para la Justicia Peruana*
> Huawei ICT Competition 2025-2026