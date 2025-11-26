
"""Módulo para definir las estructuras de datos del minimizador de flujo de caja."""

from __future__ import annotations
from typing import List, Optional

class Persona:
    """
    Representa a una persona (nodo) en el sistema de deudas.
    
    El atributo `balance` es clave:
    - Positivo (+): La persona es un acreedor (le deben dinero).
    - Negativo (-): La persona es un deudor (debe dinero).
    """
    def __init__(self, nombre: str, balance: float = 0.0):
        """
        Inicializa una Persona.
        
        Args:
            nombre (str): Nombre de la persona.
            balance (float): Balance inicial.
        """
        self.nombre = nombre
        self.balance = balance

class Transaccion:
    """Objeto simple para registrar un pago entre dos personas."""
    def __init__(self, deudor: Persona, acreedor: Persona, monto: float):
        """
        Inicializa una Transaccion.

        Args:
            deudor (Persona): La persona que paga.
            acreedor (Persona): La persona que recibe el pago.
            monto (float): El monto de la transacción.
        """
        self.deudor = deudor
        self.acreedor = acreedor
        self.monto = monto

class Pila:
    """Estructura de datos tipo LIFO (Last-In, First-Out) para almacenar transacciones."""
    def __init__(self):
        """Inicializa una Pila vacía."""
        self._items: List[Transaccion] = []

    def push(self, item: Transaccion):
        """
        Agrega una transacción a la cima de la pila.

        Args:
            item (Transaccion): La transacción a agregar.
        """
        self._items.append(item)

    def pop(self) -> Optional[Transaccion]:
        """
        Elimina y retorna la transacción en la cima de la pila.

        Returns:
            Optional[Transaccion]: La transacción eliminada o None si la pila está vacía.
        """
        if not self.is_empty():
            return self._items.pop()
        return None

    def is_empty(self) -> bool:
        """
        Verifica si la pila está vacía.

        Returns:
            bool: True si la pila no contiene elementos, False en caso contrario.
        """
        return len(self._items) == 0
    
    def __iter__(self):
        """Permite iterar sobre los elementos de la pila."""
        return iter(self._items)

class ListaBalances:
    """Contenedor para la colección de objetos Persona."""
    def __init__(self):
        """Inicializa una lista de balances vacía."""
        self.personas: List[Persona] = []

    def crear_e_insertar(self, nombre: str, balance: float) -> Persona:
        """
        Crea un objeto Persona y lo inserta en la lista.

        Args:
            nombre (str): Nombre de la nueva persona.
            balance (float): Balance inicial de la nueva persona.
        
        Returns:
            Persona: El objeto Persona recién creado.
        """
        persona = Persona(nombre, balance)
        self.personas.append(persona)
        return persona

    def eliminar_persona(self, nombre: str) -> bool:
        """
        Elimina una persona de la lista por su nombre.

        Args:
            nombre (str): El nombre de la persona a eliminar.

        Returns:
            bool: True si la persona fue encontrada y eliminada, False en caso contrario.
        """
        persona_a_eliminar = self.buscar_persona(nombre)
        if persona_a_eliminar:
            self.personas.remove(persona_a_eliminar)
            return True
        return False

    def buscar_persona(self, nombre: str) -> Optional[Persona]:
        """
        Busca una persona en la lista por su nombre.

        Args:
            nombre (str): El nombre de la persona a buscar.

        Returns:
            Optional[Persona]: El objeto Persona si se encuentra, o None.
        """
        for persona in self.personas:
            if persona.nombre == nombre:
                return persona
        return None

    def mostrar_contenido(self):
        """Imprime en consola el estado actual de los balances de todas las personas."""
        print("--- Contenido de Balances ---")
        for persona in self.personas:
            print(f"{persona.nombre}: {persona.balance:+.2f}")
        print("----------------------------")
        
    def obtener_personas(self) -> List[Persona]:
        """
        Retorna la lista de todas las personas.

        Returns:
            List[Persona]: La lista de objetos Persona.
        """
        return self.personas
