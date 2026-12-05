"""Validaciones sencillas para los datos del sistema."""


def validar_dni(dni):
    dni = str(dni).strip()
    if len(dni) != 8 or not dni.isdigit():
        raise ValueError("El DNI debe contener exactamente 8 números.")
    return dni


def validar_texto(valor, campo):
    valor = str(valor).strip()
    if not valor:
        raise ValueError(f"El campo {campo} es obligatorio.")
    return valor


def validar_monto(monto):
    monto = float(monto)
    if monto < 0:
        raise ValueError("El monto no puede ser negativo.")
    return round(monto, 2)
