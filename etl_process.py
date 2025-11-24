import boto3
import pandas as pd
import io
import numpy as np

# --- config ---
AWS_ACCESS_KEY = 'TU_AWS_ACCESS_KEY'
AWS_SECRET_KEY = 'TU_AWS_SECRET_KEY'
REGION_NAME = 'us-east-2'

BUCKET_NAME = 'entel-portfolio-data-choliwys-23' 
FILE_KEY = 'WA_Fn-UseC_-Telco-Customer-Churn.csv' 

def ejecutar_etl():
    print("Iniciando proceso ETL (Extract, Transform, Load)...")
    
    # 1. EXTRACT (extraer de AWS)
    print("1) Extrayendo datos de S3...")
    s3_client = boto3.client('s3', aws_access_key_id=AWS_ACCESS_KEY, aws_secret_access_key=AWS_SECRET_KEY, region_name=REGION_NAME)
    obj = s3_client.get_object(Bucket=BUCKET_NAME, Key=FILE_KEY)
    df = pd.read_csv(io.BytesIO(obj['Body'].read()))
    
    # 2. TRANSFORM (Limpiar y Mejorar)
    print("2) Transformando datos...")
    
    # A. Corregir TotalCharges (Convertir a numero, forzar errores a NaN y llenar con 0)
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df['TotalCharges'] = df['TotalCharges'].fillna(0)
    
    # B. Convertir Churn (Yes/No) a numerico (1/0) para poder sumar/promediar en Power BI
    df['Churn_Flag'] = df['Churn'].apply(lambda x: 1 if x == 'Yes' else 0)
    
    # C. Crear Segmentos de Antiguedad 
    # Esto ayudará a ver quien se fuga mas: los nuevos o los viejos
    def segmentar_antiguedad(meses):
        if meses <= 12: return "0-1 Año (Nuevo)"
        elif meses <= 24: return "1-2 Años"
        elif meses <= 48: return "2-4 Años"
        else: return "4+ Años (Leal)"
        
    df['Segmento_Antiguedad'] = df['tenure'].apply(segmentar_antiguedad)
    
    print(f"   -> Datos limpios. Filas: {df.shape[0]}, Columnas: {df.shape[1]}")

    # 3. LOAD (Guardar Localmente para Power BI)
    nombre_archivo_final = 'Entel_Data_Limpia.csv'
    df.to_csv(nombre_archivo_final, index=False, encoding='utf-8-sig')
    print(f"3) ¡Exito! Archivo '{nombre_archivo_final}' generado en tu carpeta.")
    print("   -> Este es el archivo que conectaras a Power BI.")

if __name__ == "__main__":
    ejecutar_etl()