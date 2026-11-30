from decimal import Decimal

class Producto:
    def __init__(self, codigo: str, nombre: str, precio: Decimal, stock: int = 0):
        if not codigo or not codigo.strip():
            raise ValueError("El código es obligatorio")
        if stock < 0:
            raise ValueError(f"Stock no válido: {stock}")
            
        self._codigo = codigo
        self._nombre = nombre
        self._precio = self._validar_precio(precio)
        self._stock = stock

    @staticmethod
    def _validar_precio(precio: Decimal) -> Decimal:
        if precio is None or precio < Decimal('0'):
            raise ValueError(f"Precio no válido: {precio}")
        return precio

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, nombre: str):
        self._nombre = nombre

    @property
    def precio(self) -> Decimal:
        return self._precio

    @precio.setter
    def precio(self, precio: Decimal):
        self._precio = self._validar_precio(precio)

    @property
    def stock(self) -> int:
        return self._stock

    def reponer(self, unidades: int):
        """Suma unidades al stock."""
        if unidades <= 0:
            raise ValueError("Las unidades deben ser positivas")
        self._stock += unidades

    def __eq__(self, otro):
        if not isinstance(otro, Producto):
            return False
        return self._codigo == otro._codigo

    def __hash__(self):
        return hash(self._codigo)

    def __str__(self):
        return f"Producto[{self._codigo}, {self._nombre}, {self._precio} €, stock {self._stock}]"