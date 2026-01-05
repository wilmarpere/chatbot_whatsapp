# logic/error_handler.py
"""
Sistema de manejo de errores y sugerencias inteligentes para el chatbot.
"""

from difflib import SequenceMatcher
from typing import List, Optional


def similarity(a: str, b: str) -> float:
    """Calcula similitud entre dos strings (0.0 a 1.0)"""
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def encontrar_comando_similar(mensaje: str, comandos_validos: List[str], umbral: float = 0.6) -> Optional[str]:
    """
    Busca el comando más similar al mensaje del usuario.
    
    Args:
        mensaje: Texto ingresado por el usuario
        comandos_validos: Lista de comandos válidos
        umbral: Umbral de similitud mínimo (0.0 a 1.0)
    
    Returns:
        El comando más similar si supera el umbral, None en caso contrario
    """
    mejor_match = None
    mejor_score = 0.0
    
    mensaje_limpio = mensaje.lower().strip()
    
    for comando in comandos_validos:
        score = similarity(mensaje_limpio, comando.lower())
        if score > mejor_score and score >= umbral:
            mejor_score = score
            mejor_match = comando
    
    return mejor_match


def normalizar_comando(mensaje: str) -> str:
    """
    Normaliza comandos comunes que el usuario puede escribir de diferentes formas.
    
    Returns:
        Comando normalizado o el mensaje original
    """
    mensaje_limpio = mensaje.lower().strip()
    
    # Mapeo de variaciones a comandos estándar
    variaciones_menu = [
        "menu", "menú", "manu", "mebu", "inicio", "home", 
        "principal", "volver", "regresar", "atras", "atrás"
    ]
    
    variaciones_salir = [
        "salir", "chao", "chau", "adios", "adiós", "bye", 
        "cerrar", "terminar", "cancelar"
    ]
    
    variaciones_ayuda = [
        "ayuda", "help", "?", "info", "información", "informacion"
    ]
    
    # Buscar similitud con comandos conocidos
    for var in variaciones_menu:
        if similarity(mensaje_limpio, var) >= 0.7:
            return "menu"
    
    for var in variaciones_salir:
        if similarity(mensaje_limpio, var) >= 0.7:
            return "0"
    
    for var in variaciones_ayuda:
        if similarity(mensaje_limpio, var) >= 0.7:
            return "ayuda"
    
    # Si es un número, devolverlo tal cual
    if mensaje_limpio.isdigit():
        return mensaje_limpio
    
    return mensaje


def generar_mensaje_error_contextual(estado: str, mensaje_invalido: str) -> str:
    """
    Genera un mensaje de error contextual según el estado actual.
    
    Args:
        estado: Estado actual del usuario
        mensaje_invalido: Mensaje que el usuario escribió
    
    Returns:
        Mensaje de error personalizado
    """
    # Intentar normalizar primero
    comando_normalizado = normalizar_comando(mensaje_invalido)
    
    if comando_normalizado == "ayuda":
        return generar_ayuda_contextual(estado)
    
    # Mensajes de error contextuales
    if estado == "esperando_documento":
        return (
            "⚠️ Por favor, escribe solo tu número de documento.\n\n"
            "📝 *Ejemplo correcto:* 123456789\n"
            "❌ *Incorrecto:* C.C. 123456789 o 12.345.678"
        )
    
    if estado == "menu_grupos" or estado.startswith("tema_grupo"):
        return (
            "⚠️ No entendí tu respuesta.\n\n"
            "💡 *Consejos:*\n"
            "• Escribe solo el *número* de la opción (1, 2, 3...)\n"
            "• Escribe *menu* para volver al inicio\n"
            "• Escribe *0* para salir"
        )
    
    if estado.startswith("preguntas_"):
        return (
            "⚠️ No reconozco esa opción.\n\n"
            "💡 *Puedes escribir:*\n"
            "• El *número* de la pregunta que te interesa\n"
            "• *menu* para ver todas las preguntas\n"
            "• *9* para volver al tema anterior\n"
            "• *0* para salir"
        )
    
    # Mensaje genérico
    return (
        "⚠️ No entendí tu mensaje.\n\n"
        "💡 Escribe *menu* para ver las opciones disponibles."
    )


def generar_ayuda_contextual(estado: str) -> str:
    """
    Genera mensaje de ayuda según el contexto actual.
    """
    if estado == "esperando_documento":
        return (
            "ℹ️ *Ayuda - Validación de Documento*\n\n"
            "Debes escribir tu número de documento de identidad.\n\n"
            "✅ Solo números, sin puntos ni espacios\n"
            "📝 Ejemplo: 123456789"
        )
    
    if estado == "menu_grupos" or estado.startswith("tema_grupo"):
        return (
            "ℹ️ *Ayuda - Navegación*\n\n"
            "Estás en un menú de opciones.\n\n"
            "✅ Escribe el número de la opción que desees\n"
            "🏠 Escribe *menu* para volver al menú principal\n"
            "🚪 Escribe *0* para salir"
        )
    
    if estado.startswith("preguntas_"):
        return (
            "ℹ️ *Ayuda - Preguntas*\n\n"
            "Estás viendo preguntas frecuentes.\n\n"
            "✅ Escribe el número de la pregunta que te interesa\n"
            "📋 Escribe *menu* para ver todas las preguntas\n"
            "⬅️ Escribe *9* para volver\n"
            "🚪 Escribe *0* para salir"
        )
    
    return (
        "ℹ️ *Ayuda General*\n\n"
        "Este es el asistente virtual del SENA CIMM.\n\n"
        "💡 *Comandos útiles:*\n"
        "• *menu* - Ver menú principal\n"
        "• *0* - Salir\n"
        "• Escribe un número para seleccionar opciones"
    )


def validar_numero_documento(texto: str) -> tuple[bool, str]:
    """
    Valida que el texto sea un número de documento válido.
    
    Returns:
        (es_valido, mensaje_error)
    """
    texto_limpio = texto.strip()
    
    # Verificar que no esté vacío
    if not texto_limpio:
        return False, "Por favor escribe tu número de documento."
    
    # Eliminar caracteres comunes que la gente suele escribir
    texto_numeros = texto_limpio.replace(".", "").replace(",", "").replace("-", "").replace(" ", "")
    
    # Verificar que solo contenga números
    if not texto_numeros.isdigit():
        return False, "El documento debe contener solo números. No incluyas puntos, comas ni espacios."
    
    # Verificar longitud razonable (entre 6 y 12 dígitos)
    if len(texto_numeros) < 6 or len(texto_numeros) > 12:
        return False, "El número de documento debe tener entre 6 y 12 dígitos."
    
    return True, texto_numeros


def sugerir_opciones_validas(opciones: List[str], max_sugerencias: int = 5) -> str:
    """
    Genera texto con sugerencias de opciones válidas.
    """
    if not opciones:
        return ""
    
    opciones_limitadas = opciones[:max_sugerencias]
    texto = "💡 *Opciones disponibles:*\n"
    
    for opcion in opciones_limitadas:
        texto += f"• {opcion}\n"
    
    return texto
