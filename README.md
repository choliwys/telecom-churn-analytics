# 📡 Telecom Churn Analytics Pipeline

![Status](https://img.shields.io/badge/Status-Completed-success)
![Python](https://img.shields.io/badge/Python-3.9.13-blue)
![AWS](https://img.shields.io/badge/Cloud-AWS%20S3-orange)
![PowerBI](https://img.shields.io/badge/BI-Power%20BI-yellow)

Un pipeline de datos End-to-End diseñado para analizar y predecir la fuga de clientes (Churn) en el sector de telecomunicaciones. Este proyecto integra Ingeniería de Datos en la nube (AWS) con Inteligencia de Negocios para la toma de decisiones estratégicas.

![Dashboard Preview](assets/churn-dashboard.png)
*(Vista previa del Dashboard interactivo generado)*

## 💼 El Reto de Negocio
En el sector telecomunicaciones, la rotación de clientes impacta directamente en la rentabilidad. El objetivo fue transformar datos crudos y dispersos en insights visuales que respondan:
1. ¿Qué segmento de clientes tiene la mayor tasa de abandono?
2. ¿Cómo influye el tipo de contrato y método de pago en la fidelidad?
3. ¿Cuál es el impacto financiero mensual de la fuga?

## ⚙️ Arquitectura de la Solución

El flujo de trabajo sigue un proceso **ETL (Extract, Transform, Load)** moderno:

1.  **Ingesta (Cloud Storage):** * Almacenamiento de dataset crudo en **AWS S3** (Bucket privado).
    * Gestión de accesos mediante políticas **IAM** (Principio de Mínimo Privilegio).
2.  **Procesamiento (Python & Pandas):**
    * Conexión segura vía `boto3`.
    * Limpieza de datos: Manejo de valores nulos y conversión de tipos.
    * *Feature Engineering:* Creación de segmentos de antigüedad para análisis de cohortes.
3.  **Visualización (Power BI):**
    * Conexión al dataset procesado.
    * Creación de medidas DAX y visualizaciones interactivas.

## 🛠️ Stack Tecnológico

* **Lenguaje:** Python 3.9.13
* **Librerías:** `boto3` (AWS SDK), `pandas`, `numpy`
* **Cloud:** Amazon Web Services (S3, IAM)
* **Visualización:** Microsoft Power BI
* **Fuente de Datos:** [Telco Customer Churn Dataset (Kaggle)](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

## 🚀 Cómo ejecutar el script ETL

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/choliwys/telecom-churn-analytics.git](https://github.com/choliwys/telecom-churn-analytics.git)
    cd telecom-churn-analytics
    ```

2.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configuración AWS:**
    * Se requiere configurar un bucket S3 y usuario IAM con permisos `AmazonS3ReadOnlyAccess`.
    * Configurar credenciales en el script o variables de entorno.

4.  **Ejecutar:**
    ```bash
    python etl_process.py
    ```
    *Output esperado: `Entel_Data_Limpia.csv` generado localmente.*

## 📈 Resultados Clave (Insights)
* Se identificó que los clientes con contratos **"Mes a Mes"** representan el mayor riesgo de fuga.
* Los nuevos usuarios (0-1 año) tienen una tasa de deserción significativamente más alta, sugiriendo la necesidad de mejorar el proceso de *Onboarding*.

---
*Desarrollado por [Arturo Adrianzén](https://www.linkedin.com/in/aadrianzen/) - Estudiante de Ingeniería de Software UPC.*