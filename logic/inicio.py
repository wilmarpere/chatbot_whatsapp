from typing import Dict, Optional
from database.db import buscar_usuario_por_documento


user_data: Dict[str, Dict[str, Optional[str]]] = {}


# Mensajes en formato JSON

MENSAJE_BIENVENIDA = {
    "type": "text",
    "title": "¡Hola! 👋 Bienvenido(a)",
    "body": (
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "🏛️ *SENA CIMM*\n"
        "_Centro Industrial de Mantenimiento y Manufactura_\n"
        "━━━━━━━━━━━━━━━━━━━━━\n\n"
        "🤖 Soy tu asistente virtual y estoy aquí para ayudarte con:\n\n"
        "📜 Certificación\n"
        "📚 Programas de formación\n"
        "📝 Inscripciones\n"
        "📊 Seguimiento de matrícula\n\n"
        "━━━━━━━━━━━━━━━━━━━━━\n\n"
        "Para continuar, escribe tu número de documento:\n\n"
        "✅ Solo números, sin puntos ni espacios\n"
        "📝 Ejemplo: 123456789\n\n"
        "💡 _Tip: Escribe *menu* en cualquier momento para volver al inicio_"
    ),
}

def mensaje_documento_requerido() -> dict:
    return {
        "type": "text",
        "title": "🔎 Validación requerida",
        "body": (
            "Indica tu número de documento para continuar.\n"
            "• Solo números, sin puntos ni espacios.\n"
            "• Ejemplo: 123456789"
        )
    }

def mensaje_documento_verificado(nombre: str) -> dict:
    return {
        "type": "text",
        "title": "✅ Documento verificado",
        "body": (
            f"¡Hola, **{nombre}**! Tu registro fue confirmado correctamente.\n\n"
            "A continuación verás el menú principal."
        )
    }

def mensaje_documento_no_encontrado() -> dict:
    return {
        "type": "text",
        "title": "⚠️ Documento no encontrado",
        "body": (
            "No encontramos tu documento en nuestro sistema.\n\n"
            "Podrás continuar con información general.\n"
            "A continuación verás el menú principal. Escribe el número de la opción que desees (por ejemplo: *1*)."
        )
    }


# Renderizador JSON → texto
def render_text(msg: dict) -> str:
    """
    Convierte un mensaje JSON a texto plano para WhatsApp.
    Soporta 'text'. Mantiene estilo y negritas.
    """
    if not isinstance(msg, dict):
        return str(msg)

    msg_type = msg.get("type", "text")
    title = msg.get("title")
    body = msg.get("body", "")

    if msg_type == "text":
        if title and body:
            return f"{title}\n\n{body}"
        if title:
            return title
        return body

    # Fallback
    return body or ""


# Flujo de inicio
def iniciar_conversacion(estado_usuario: Dict[str, str], sender: str) -> str:
    estado_usuario[sender] = "esperando_documento"
    return render_text(MENSAJE_BIENVENIDA)

def procesar_documento(estado_usuario: Dict[str, str], sender: str, mensaje: str) -> str:
   
    documento = (mensaje or "").strip()
    if not documento:
        return render_text(mensaje_documento_requerido())

    nombre = buscar_usuario_por_documento(documento)

    if nombre:
        estado_usuario[sender] = "menu_principal"
        user_data[sender] = {"nombre": nombre, "documento": documento, "registrado": "1"}
        return render_text(mensaje_documento_verificado(nombre))
    else:
        estado_usuario[sender] = "menu_principal"
        user_data[sender] = {"nombre": None, "documento": documento, "registrado": "0"}
        return render_text(mensaje_documento_no_encontrado())