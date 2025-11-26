Minimizador de Flujo de Caja

Proyecto realizado por: CESAR PINTO, MIZBAR CONTRERAS, ALDAIR GONZALES

Descripción Técnica:
Este proyecto está desarrollado en Python y utiliza la librería PySimpleGUI para la interfaz gráfica. La lógica principal implementa estructuras de datos personalizadas (Pila, Lista) y un algoritmo de minimización recursivo para optimizar un flujo de transacciones financieras.


Configuración del Entorno

1.  Crear y activar un entorno virtual:
    -   En macOS y Linux:
        python3 -m venv venv
        source venv/bin/activate
    -   En Windows:
        python -m venv venv
        .\venv\Scripts\activate

2.  Instalar las dependencias:
    Asegúrate de que tu entorno virtual esté activado y luego ejecuta:
    pip install -r requirements.txt


Cómo Usar la Aplicación

Una vez que las dependencias estén instaladas, puedes iniciar la aplicación ejecutando:

python main.py

Se abrirá una ventana donde podrás:
-   Añadir transacciones (deudor, acreedor, monto).
-   Ver la lista de transacciones.
-   Calcular y minimizar el flujo de pagos.
