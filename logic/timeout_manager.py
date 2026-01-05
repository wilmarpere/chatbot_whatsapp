# logic/timeout_manager.py
"""
Gestor de timeouts e inactividad para el chatbot.
Detecta inactividad y envía mensajes de despedida automática.
"""

from datetime import datetime, timedelta
from typing import Dict

# Almacena la última actividad de cada usuario
# Estructura: {sender: datetime}
ultima_actividad: Dict[str, datetime] = {}

# Tiempo de inactividad en minutos
TIMEOUT_MINUTOS = 5


def registrar_actividad(sender: str) -> None:
    """
    Registra la actividad actual del usuario.
    """
    ultima_actividad[sender] = datetime.now()


def verificar_timeout(sender: str) -> bool:
    """
    Verifica si el usuario ha excedido el tiempo de inactividad.
    
    Returns:
        True si hay timeout, False si sigue activo
    """
    if sender not in ultima_actividad:
        return False
    
    ultima = ultima_actividad[sender]
    ahora = datetime.now()
    diferencia = ahora - ultima
    
    return diferencia > timedelta(minutes=TIMEOUT_MINUTOS)


def limpiar_actividad(sender: str) -> None:
    """
    Limpia el registro de actividad del usuario.
    """
    if sender in ultima_actividad:
        del ultima_actividad[sender]


def obtener_tiempo_inactivo(sender: str) -> int:
    """
    Obtiene los minutos de inactividad del usuario.
    
    Returns:
        Minutos de inactividad, 0 si no hay registro
    """
    if sender not in ultima_actividad:
        return 0
    
    ultima = ultima_actividad[sender]
    ahora = datetime.now()
    diferencia = ahora - ultima
    
    return int(diferencia.total_seconds() / 60)


def generar_mensaje_timeout() -> str:
    """
    Genera el mensaje de despedida por inactividad.
    """
    return (
        "⏰ *Sesión cerrada por inactividad*\n\n"
        "Hemos notado que llevas un tiempo sin interactuar.\n\n"
        "Tu sesión se ha cerrado automáticamente por seguridad.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━\n\n"
        "🏛️ *SENA CIMM*\n"
        "_Centro Industrial de Mantenimiento y Manufactura_\n\n"
        "💬 Cuando quieras volver, escribe *hola* para iniciar una nueva conversación.\n\n"
        "¡Hasta pronto! 👋"
    )
