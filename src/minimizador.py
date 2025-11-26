
"""Módulo para la lógica de minimización de flujo de caja."""

import heapq
from typing import List, Tuple

from estructuras import ListaBalances, Pila, Persona, Transaccion

class Minimizador:
    """Contiene la lógica para calcular el flujo mínimo de transacciones."""

    def __init__(self, lista_balances: ListaBalances):
        """
        Inicializa el Minimizador con una lista de balances.

        Args:
            lista_balances (ListaBalances): La lista de personas y sus balances.
        """
        self.lista_balances = lista_balances

    def obtener_max_min_balances(self, personas: List[Persona]) -> Tuple[int, int]:
        """
        Encuentra los índices del máximo acreedor y el mínimo deudor.
        
        Simula una Cola de Prioridad (Heap) para encontrar rápidamente a la 
        persona con el balance más alto (acreedor) y más bajo (deudor).

        Args:
            personas (List[Persona]): La lista de personas a evaluar.

        Returns:
            Tuple[int, int]: Una tupla con los índices del máximo acreedor y mínimo deudor.
        """
        max_acreedor_idx, min_deudor_idx = -1, -1
        max_balance, min_balance = float('-inf'), float('inf')

        for i, persona in enumerate(personas):
            if persona.balance > max_balance:
                max_balance = persona.balance
                max_acreedor_idx = i
            
            if persona.balance < min_balance:
                min_balance = persona.balance
                min_deudor_idx = i
        
        return max_acreedor_idx, min_deudor_idx

    def minimizar_flujo_caja_recursivo(self, pila_transacciones: Pila):
        """
        Función recursiva central para minimizar el flujo de caja.

        Esta función se autollama para liquidar todas las deudas.

        Condición Base:
            Se alcanza cuando todos los balances son (aproximadamente) cero, 
            lo que significa que todas las deudas han sido liquidadas.
        
        Paso Recursivo:
            1. Encuentra al mayor deudor y al mayor acreedor.
            2. Calcula el monto a transaccionar (el mínimo entre la deuda y el crédito).
            3. Crea y registra la transacción en la pila.
            4. Ajusta los balances de ambas personas.
            5. Se vuelve a llamar a sí misma con los balances actualizados.

        Args:
            pila_transacciones (Pila): La pila donde se almacenarán las transacciones resultantes.
        """
        personas = self.lista_balances.obtener_personas()
        max_acreedor_idx, min_deudor_idx = self.obtener_max_min_balances(personas)

        # Condición Base: si no hay deudor o acreedor, o sus balances son cero.
        if max_acreedor_idx == -1 or min_deudor_idx == -1 or \
           abs(personas[max_acreedor_idx].balance) < 0.01 and \
           abs(personas[min_deudor_idx].balance) < 0.01:
            return

        deudor = personas[min_deudor_idx]
        acreedor = personas[max_acreedor_idx]

        # Paso recursivo
        monto = min(abs(deudor.balance), acreedor.balance)

        # Crear y registrar la transacción
        transaccion = Transaccion(deudor=deudor, acreedor=acreedor, monto=monto)
        pila_transacciones.push(transaccion)

        # Ajustar balances
        deudor.balance += monto
        acreedor.balance -= monto
        
        # Autollamada
        self.minimizar_flujo_caja_recursivo(pila_transacciones)
