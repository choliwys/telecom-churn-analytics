import boto3
import pandas as pd
import io

# 1. CONFIG
AWS_ACCESS_KEY = 'TU_AWS_ACCESS_KEY'
AWS_SECRET_KEY = 'TU_AWS_SECRET_KEY'
REGION_NAME = 'us-east-2'

BUCKET_NAME = 'entel-portfolio-data-choliwys-23' 
FILE_KEY = 'WA_Fn-UseC_-Telco-Customer-Churn.csv' 

def cargar_data_desde_s3():
    print(f"Conectando a AWS S3...")
    
    try:
        # Crear el cliente de S3
        s3_client = boto3.client(
            's3',
            aws_access_key_id=AWS_ACCESS_KEY,
            aws_secret_access_key=AWS_SECRET_KEY,
            region_name=REGION_NAME
        )

        # Obtener el archivo objetov
        response = s3_client.get_object(Bucket=BUCKET_NAME, Key=FILE_KEY)
        
        # Leer el contenido
        status = response.get("ResponseMetadata", {}).get("HTTPStatusCode")
        
        if status == 200:
            print(f"Conexión exitosa. Descargando archivo...")
            df = pd.read_csv(io.BytesIO(response['Body'].read()))
            
            print("\nVISTA PREVIA DE LOS DATOS:")
            print(df.head()) # Muestra las primeras 5 filas
            print(f"\nDimensiones del dataset: {df.shape}")
            return df
        else:
            print(f"Error en la respuesta de AWS: {status}")

    except Exception as e:
        print(f"Error conectando: {e}")

if __name__ == "__main__":
    dataframe = cargar_data_desde_s3()