import PySimpleGUI as sg
from typing import List, Dict, Tuple
import sys
import os

# Añadir el directorio 'src' al path para poder importar los módulos
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from estructuras import ListaBalances, Pila
    from minimizador import Minimizador
except ImportError as e:
    # Si falla la importación, mostrar un popup de error
    sg.popup_error(f"Error de importación: {e}\nAsegúrate de que la carpeta 'src' está en el mismo directorio que main.py")
    sys.exit(1)

def minimize_cashflow(transactions: List[Tuple[str, str, float]]) -> List[str]:
    """
    Orquesta el proceso de minimización de flujo de caja.

    1. Calcula los balances finales de cada persona a partir de las transacciones.
    2. Prepara las estructuras de datos (`ListaBalances`) para la lógica de negocio.
    3. Llama al `Minimizador` para obtener la pila de transacciones optimizadas.
    4. Devuelve una lista de strings con los resultados.
    """
    if not transactions:
        sg.popup_info("No hay transacciones para minimizar.")
        return []

    # 1. Calcular balances
    balances: Dict[str, float] = {}
    for debtor, creditor, amount in transactions:
        balances[debtor] = balances.get(debtor, 0) - amount
        balances[creditor] = balances.get(creditor, 0) + amount

    # 2. Preparar estructuras
    lista_balances = ListaBalances()
    for name, balance in balances.items():
        # Solo añadir personas con balance no nulo para optimizar
        if abs(balance) > 0.01:
            lista_balances.crear_e_insertar(name, balance)

    # 3. Llamar al minimizador
    minimizador = Minimizador(lista_balances)
    pila_resultado = Pila()
    minimizador.minimizar_flujo_caja_recursivo(pila_resultado)

    # 4. Preparar y devolver resultados
    result_strings = []
    if pila_resultado.is_empty():
        result_strings.append("Todas las deudas están saldadas.")
        result_strings.append("No se requieren pagos.")
    else:
        for transaccion in pila_resultado:
            deudor_nombre = transaccion.deudor.nombre
            acreedor_nombre = transaccion.acreedor.nombre
            monto = transaccion.monto
            result_strings.append(f"{deudor_nombre} paga a {acreedor_nombre}: ${monto:,.2f}")
    
    return result_strings


def main():
    """Función principal que crea y ejecuta la aplicación de PySimpleGUI."""
    
    # --- Colores y Fuentes ---
    CHERRY_RED = "#A20000"
    WHITE = "#FFFFFF"
    LIGHT_GRAY = "#F0F0F0"
    TEXT_COLOR = "#333333"
    
    sg.theme_background_color(LIGHT_GRAY)
    sg.theme_text_color(TEXT_COLOR)
    sg.theme_input_background_color(WHITE)
    sg.theme_button_color((WHITE, CHERRY_RED))

    title_font = ("Helvetica", 14, "bold")
    label_font = ("Helvetica", 10)
    button_font = ("Helvetica", 10, "bold")

    # --- Almacenamiento de Datos ---
    transactions: List[Tuple[str, str, float]] = []
    transaction_strings: List[str] = []
    all_transaction_strings: List[str] = []
    balances: Dict[str, float] = {}

    # --- Definición del Layout ---
    
    # --- 1. Panel de Entrada ---
    input_frame = [
        [sg.Text("Añadir Nueva Transacción", font=title_font, text_color=CHERRY_RED, background_color=WHITE)],
        [sg.Text("Deudor (quién paga):", size=(18, 1), font=label_font, background_color=WHITE), 
         sg.Input(key="-DEBTOR-", size=(25, 1))],
        [sg.Text("Acreedor (quién recibe):", size=(18, 1), font=label_font, background_color=WHITE), 
         sg.Input(key="-CREDITOR-", size=(25, 1))],
        [sg.Text("Monto:", size=(18, 1), font=label_font, background_color=WHITE), 
         sg.Input(key="-AMOUNT-", size=(25, 1))],
        [sg.Button("Agregar Transacción", font=button_font, key="-ADD-", expand_x=True)]
    ]
    
    # --- 2. Panel de Visualización de Transacciones ---
    display_layout = [
        [sg.Text("Transacciones Ingresadas", font=title_font, text_color=CHERRY_RED)],
        [sg.Input(key='-SEARCH-', enable_events=True, size=(28,1), expand_x=True), sg.Button('Limpiar', key='-CLEAR_SEARCH-')],
        [sg.Listbox(values=transaction_strings, size=(40, 8), key="-TRANSACTIONS_LIST-", expand_y=True, expand_x=True)],
        [sg.Button("Eliminar Transacción", font=button_font, key="-DELETE_TRANSACTION-", expand_x=True)]
    ]

    # --- 3. Panel de Balances y Resultados ---
    balances_layout = [
        [sg.Text("Balances por Persona", font=title_font, text_color=CHERRY_RED)],
        [sg.Listbox(values=[], size=(40, 5), key="-BALANCES_LIST-", expand_y=True, expand_x=True)],
        [sg.Button("Calcular Balances", font=button_font, key="-CALCULATE_BALANCES-", expand_x=True),
         sg.Button("Eliminar Persona", font=button_font, key="-DELETE_PERSON-", expand_x=True)],
    ]

    result_layout = [
        [sg.Text("Resultado Optimizado", font=title_font, text_color=CHERRY_RED)],
        [sg.Listbox(values=[], size=(40, 5), key="-RESULT_LIST-", expand_y=True, expand_x=True)],
    ]

    # --- Layout Completo ---
    col1 = sg.Column(display_layout, expand_x=True, expand_y=True)
    col2 = sg.Column([
        [sg.Frame("", balances_layout, background_color=WHITE, border_width=1, expand_x=True)],
        [sg.Frame("", result_layout, background_color=WHITE, border_width=1, expand_x=True, pad=(0, (10,0)))]
    ], expand_x=True, expand_y=True)

    layout = [
        [sg.Frame("", input_frame, background_color=WHITE, border_width=1, expand_x=True, pad=(0, (0,10)))],
        [col1, col2],
        [sg.Button("Minimizar Deudas", font=button_font, key="-MINIMIZE-", expand_x=True, pad=(0, 10))]
    ]
    
    # --- Creación de la Ventana ---
    window = sg.Window("Minimizador de Flujo de Caja", layout, resizable=True, finalize=True, size=(900, 600))
    window["-DEBTOR-"].set_focus()

    def calculate_and_update_balances():
        """Calcula los balances desde la lista de transacciones y actualiza el listbox."""
        balances.clear()
        for debtor, creditor, amount in transactions:
            balances[debtor] = balances.get(debtor, 0) - amount
            balances[creditor] = balances.get(creditor, 0) + amount
        
        balance_strings = [f"{name}: ${bal:,.2f}" for name, bal in balances.items() if abs(bal) > 0.01]
        window["-BALANCES_LIST-"].update(values=balance_strings)

    # --- Bucle de Eventos ---
    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED:
            break

        if event == "-ADD-":
            debtor = values["-DEBTOR-"].strip().title()
            creditor = values["-CREDITOR-"].strip().title()
            amount_str = values["-AMOUNT-"].strip()

            if not debtor or not creditor or not amount_str:
                sg.popup_warning("Todos los campos son obligatorios.", title="Campo Vacío")
                continue
            
            if debtor == creditor:
                sg.popup_warning("El deudor y el acreedor no pueden ser la misma persona.", title="Transacción Inválida")
                continue

            try:
                amount = float(amount_str)
                if amount <= 0:
                    raise ValueError("El monto debe ser positivo.")
            except ValueError:
                sg.popup_warning("Por favor, ingrese un número positivo para el monto.", title="Monto Inválido")
                continue

            # Almacenar y mostrar la transacción
            transactions.append((debtor, creditor, amount))
            new_transaction_string = f"{debtor} debe a {creditor}: ${amount:,.2f}"
            transaction_strings.append(new_transaction_string)
            all_transaction_strings.append(new_transaction_string)
            window["-TRANSACTIONS_LIST-"].update(values=all_transaction_strings)
            window["-SEARCH-"].update("") # Limpiar búsqueda
            
            # Limpiar campos de entrada
            window["-DEBTOR-"].update("")
            window["-CREDITOR-"].update("")
            window["-AMOUNT-"].update("")
            window["-DEBTOR-"].set_focus()

            # Recalcular balances
            calculate_and_update_balances()

        if event == "-MINIMIZE-":
            results = minimize_cashflow(transactions)
            window["-RESULT_LIST-"].update(values=results)

        if event == "-DELETE_TRANSACTION-":
            selected_items = values["-TRANSACTIONS_LIST-"]
            if not selected_items:
                sg.popup_warning("Por favor, seleccione una transacción para eliminar.", title="Ninguna selección")
                continue

            selected_item = selected_items[0]
            try:
                # Encuentra el índice en la lista original y elimina
                original_idx = all_transaction_strings.index(selected_item)
                all_transaction_strings.pop(original_idx)
                transactions.pop(original_idx)

                # Actualiza la lista visible
                search_term = values['-SEARCH-'].strip().lower()
                if search_term:
                    transaction_strings = [s for s in all_transaction_strings if search_term in s.lower()]
                else:
                    transaction_strings = list(all_transaction_strings)
                
                window["-TRANSACTIONS_LIST-"].update(values=transaction_strings)
                calculate_and_update_balances()

            except ValueError:
                sg.popup_error("Error al intentar eliminar la transacción.", title="Error")

        if event == "-SEARCH-":
            search_term = values['-SEARCH-'].strip().lower()
            if search_term:
                filtered_strings = [s for s in all_transaction_strings if search_term in s.lower()]
                window["-TRANSACTIONS_LIST-"].update(values=filtered_strings)
            else:
                window["-TRANSACTIONS_LIST-"].update(values=all_transaction_strings)

        if event == "-CLEAR_SEARCH-":
            window["-SEARCH-"].update("")
            window["-TRANSACTIONS_LIST-"].update(values=all_transaction_strings)
        
        if event == "-CALCULATE_BALANCES-":
            calculate_and_update_balances()

        if event == "-DELETE_PERSON-":
            selected_balances = values["-BALANCES_LIST-"]
            if not selected_balances:
                sg.popup_warning("Por favor, seleccione una persona de la lista de balances para eliminar.", title="Ninguna selección")
                continue
            
            # Extraer el nombre de la persona del string "Nombre: $Balance"
            person_to_delete = selected_balances[0].split(":")[0]

            # Filtrar las listas para eliminar transacciones que involucren a la persona
            new_transactions = [t for t in transactions if person_to_delete not in (t[0], t[1])]
            new_transaction_strings = [s for s in all_transaction_strings if person_to_delete.lower() not in s.lower()]
            
            if len(new_transactions) == len(transactions):
                sg.popup_info(f"No se encontraron transacciones para '{person_to_delete}'.", title="Info")
                continue
            
            transactions = new_transactions
            all_transaction_strings = new_transaction_strings
            
            # Actualizar la lista de transacciones visible
            window["-TRANSACTIONS_LIST-"].update(values=all_transaction_strings)
            window["-SEARCH-"].update("") # Limpiar búsqueda
            
            # Recalcular y actualizar balances
            calculate_and_update_balances()
            window["-RESULT_LIST-"].update(values=[]) # Limpiar resultados anteriores
            sg.popup(f"Se eliminaron todas las transacciones de '{person_to_delete}'.")


    window.close()


if __name__ == "__main__":
    main()
