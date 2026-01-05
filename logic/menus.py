from typing import List,Dict,Optional,Tuple
import re 
from logic.contenido import obtener_contenido_tema,obtener_respuesta

# Mensaje de despedida con branding SENA
MENSAJE_DESPEDIDA = (
    "━━━━━━━━━━━━━━━━━━━━━\n"
    "👋 *Sesión Finalizada*\n"
    "━━━━━━━━━━━━━━━━━━━━━\n\n"
    "Gracias por utilizar nuestro asistente virtual.\n\n"
    "🏛️ *SENA CIMM*\n"
    "_Centro Industrial de Mantenimiento y Manufactura_\n\n"
    "📍 *Nuestras sedes:*\n"
    "• Sogamoso: CRA 12 55A-51\n"
    "• Duitama: Ciudadela Industrial\n"
    "• Chiquinquirá: Carrera 8 No 14-68\n\n"
    "💬 Escribe *hola* cuando quieras volver.\n\n"
    "¡Hasta pronto! 🎓"
)

NUM_TO_EMOJI = {
    "0": "0️⃣",
    "1": "1️⃣",
    "2": "2️⃣",
    "3": "3️⃣",
    "4": "4️⃣",
    "5": "5️⃣",
    "6": "6️⃣",
    "7": "7️⃣",
    "8": "8️⃣",
    "9": "9️⃣",
    "10": "1️⃣0️⃣",
    "11": "1️⃣1️⃣",
}

def render_menu_pretty(menu_json: dict) -> str: 
    if not isinstance(menu_json, dict) or menu_json.get("type") != "menu":
        return ""
    
    title = menu_json.get("title", "")
    subtitle = menu_json.get("subtitle") or "Escribe el número de tu opción:"
    options: List[Dict[str, str]] = menu_json.get("options", [])
    
    lines: List[str] = []
    if title:
        lines.append(f"{title}")
    lines.append("")
    lines.append(subtitle)
    lines.append("")
    
    for opt in options:
        key = opt.get("key", "")
        # Asegurar que key es string
        if isinstance(key, list):
            key = str(key[0]) if key else ""
        key = str(key).strip()
        label = opt.get("label", "").strip()
        emoji = NUM_TO_EMOJI.get(key, key)
        lines.append(f"{emoji} {label}")
    
    return "\n".join(lines)
        
def parse_menu_selection_numeric(user_text: str, menu_json: dict) -> Optional[str]:
    
    if not isinstance(menu_json, dict) or menu_json.get("type") != "menu":
        return None

    raw = (user_text or "").strip()
    if not raw:
        return None

    m = re.match(r"^\s*(\d+)", raw)
    if not m:
        return None
    key = m.group(1)

    valid_keys = {opt.get("key") for opt in menu_json.get("options", [])}
    return key if key in valid_keys else None


#NIVEL 1: menú de Grupos (4)

def menu_grupos_pretty(nombre: Optional[str] = None, registrado: bool = False) -> dict:
    """
    Menú principal (nivel 1) con 4 grupos.
    Si el usuario está registrado, muestra todas las opciones.
    Si no está registrado, solo muestra inscripción y oferta educativa.
    """
    saludo = f"🏠 Menú Principal - {nombre}" if (registrado and nombre) else "🏠 Menú Principal"
    
    if registrado:
        # Usuario registrado: mostrar todas las opciones
        options = [
            {"key": "1", "label": "Certificación"},
            {"key": "2", "label": "Programas y Soporte"},
            {"key": "3", "label": "Inscripción y Oferta Educativa"},
            {"key": "4", "label": "Seguimiento y Soporte"},
            {"key": "5", "label": "📞 Contactos y Atención"},
            {"key": "0", "label": "Salir"},
        ]
    else:
        # Usuario NO registrado: solo inscripción y oferta (renumerado a 1)
        options = [
            {"key": "1", "label": "Inscripción y Oferta Educativa"},
            {"key": "2", "label": "📞 Contactos y Atención"},
            {"key": "0", "label": "Salir"},
        ]
    
    return {
        "type": "menu",
        "mode": "pretty",
        "title": saludo,
        "subtitle": "Escribe el número de tu opción:",
        "options": options,
    }
    
    
    
#NIVEL 2: Submeús por Grupo (temas)

def submenu_grupo_1_pretty() -> dict:
    """Grupo 1: Certificación"""
    return {
        "type": "menu",
        "mode": "pretty",
        "title": "📜 Certificación",
        "subtitle": "¿Qué necesitas saber sobre tu certificado?",
        "options": [
            {"key": "1", "label": "Consultas generales sobre certificación"},
            {"key": "2", "label": "Proceso de solicitud de certificación"},
            {"key": "3", "label": "Estado y seguimiento de certificación"},
            {"key": "9", "label": "Volver al menú principal"},
            {"key": "0", "label": "Salir"},
        ],
    }
    
    
def submenu_grupo_2_pretty()-> dict:
    """Grupo 2: Programas y Soporte"""
    return{
        "type":"menu",
        "mode": "pretty",
        "title": "📚 Programas y Soporte",
        "subtitle": "¿En qué puedo ayudarte?",
        "options":[
            {"key": "1", "label": "Certificación de programas específicos"},
            {"key": "2", "label": "Problemas y soporte de certificados"},
            {"key": "3", "label": "Información adicional"},
            {"key": "9", "label": "Volver al menú principal"},
            {"key": "0", "label": "Salir"},
        ],
        
    }
    
    
def submenu_grupo_3_pretty() -> dict:
    """Grupo 3: Inscripción y Oferta"""
    return {
        "type": "menu",
        "mode": "pretty",
        "title": "📝 Inscripción y Oferta Educativa",
        "subtitle": "¿Qué quieres saber sobre inscripciones y programas?",
        "options": [
            {"key": "1", "label": "Requisitos de ingreso"},
            {"key": "2", "label": "Registro e inscripción"},
            {"key": "3", "label": "Programas y oferta educativa"},
            {"key": "9", "label": "Volver al menú principal"},
            {"key": "0", "label": "Salir"},
        ],
    }
    
    
       
def submenu_grupo_4_pretty()-> dict:
    """Grupo 4: Seguimiento y Soporte"""
    return {
        "type": "menu",
        "mode": "pretty",
        "title": "📊 Seguimiento y Soporte",
        "subtitle": "¿Qué necesitas saber sobre tu matrícula o seguimiento?",
        "options": [
            {"key": "1", "label": "Seguimiento de matrícula"},
            {"key": "2", "label": "Información adicional y soporte"},
            {"key": "9", "label": "Volver al menú principal"},
            {"key": "0", "label": "Salir"},
        ],
    }


def mostrar_contactos_rapidos() -> str:
    """
    Muestra información de contactos rápidos y plataformas del SENA CIMM
    """
    return (
        "📞 *CONTACTOS RÁPIDOS - SENA CIMM*\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "📧 *CORREOS ELECTRÓNICOS*\n\n"
        "🎓 Certificación:\n"
        "• certificacioncimm@sena.edu.co\n\n"
        "📚 Asistencia Educativa:\n"
        "• aeducativa@sena.edu.co\n"
        "• aeducativacimm@sena.edu.co\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "🌐 *PLATAFORMAS ONLINE*\n\n"
        "📜 Certificados:\n"
        "• certificados.sena.edu.co\n"
        "• certificacion.sgdcimm.sena.edu.co\n\n"
        "📋 Inscripciones y Oferta:\n"
        "• betowa.sena.edu.co\n"
        "• oferta.senasofiaplus.edu.co\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "📱 *WHATSAPP*\n\n"
        "• +57 321 2967352\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "🏢 *ATENCIÓN PRESENCIAL*\n"
        "(Servicio al Ciudadano)\n\n"
        "📍 *Sogamoso:*\n"
        "CRA 12 55A-51\n\n"
        "📍 *Duitama:*\n"
        "CIUDADELA INDUSTRIAL SENA CIMM\n\n"
        "📍 *Chiquinquirá:*\n"
        "CARRERA 8 NO 14-68\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "💡 *Tip:* Puedes explorar el menú completo para información detallada sobre cada tema.\n\n"
        "Escribe *menu* para volver al menú principal."
    )

    
#Nivel 3: Menús de Preguntas por tema 

def menu_preguntas_pretty(grupo: int, tema: int) -> dict:
    """
    Genera el menú de preguntas para un tema específico.
    """
    contenido = obtener_contenido_tema(grupo, tema)
    if not contenido:
        return {
            "type": "menu",
            "mode": "pretty",
            "title": "Tema no encontrado",
            "subtitle": "",
            "options": [
                {"key": "9", "label": "Volver"},
                {"key": "0", "label": "Salir"}
            ]
        }
    
    titulo = contenido.get("titulo", "Preguntas")
    preguntas = contenido.get("preguntas", {})
    
    # Crear subtítulo contextual según el título del tema
    titulo_lower = titulo.lower()
    if "certificación" in titulo_lower or "certificado" in titulo_lower:
        subtitle = f"¿Qué quieres saber sobre {titulo.lower()}?"
    elif "matrícula" in titulo_lower or "seguimiento" in titulo_lower:
        subtitle = f"¿Qué necesitas saber sobre {titulo.lower()}?"
    elif "inscripción" in titulo_lower or "registro" in titulo_lower:
        subtitle = f"¿En qué puedo ayudarte con {titulo.lower()}?"
    elif "requisitos" in titulo_lower or "ingreso" in titulo_lower:
        subtitle = f"¿Qué te gustaría saber sobre {titulo.lower()}?"
    elif "programas" in titulo_lower or "oferta" in titulo_lower:
        subtitle = f"¿Qué quieres saber sobre {titulo.lower()}?"
    else:
        subtitle = f"¿En qué puedo ayudarte con {titulo.lower()}?"
    
    options = []
    for key in sorted(preguntas.keys(), key=lambda x: int(x)):
        pregunta_data = preguntas[key]
        pregunta_texto = pregunta_data.get("pregunta", f"Pregunta {key}")
        options.append({"key": key, "label": pregunta_texto})
    
    options.append({"key": "9", "label": "Volver al tema anterior"})
    options.append({"key": "0", "label": "Salir"})
    
    return {
        "type": "menu",
        "mode": "pretty",
        "title": titulo,
        "subtitle": subtitle,
        "options": options
    }
    
    
#Handlers de navegacion 
def handle_grupos_selection(selection_key: str, registrado: bool = True) -> Tuple[str, str]:
    """
    manejamos la selección del menú principal (nivel 1).
    """
    
    # Usuario no registrado: ajustar mapeo
    if not registrado:
        if selection_key == "1":
            selection_key = "3"  # Inscripción
        elif selection_key == "2":
            return (mostrar_contactos_rapidos(), "menu_grupos")  # Contactos
    
    # Usuario registrado o ajustado
    if selection_key == "5":
        return (mostrar_contactos_rapidos(), "menu_grupos")
    
    mapping = {
        "1": ("", "tema_grupo_1"),
        "2": ("", "tema_grupo_2"),
        "3": ("", "tema_grupo_3"),
        "4": ("", "tema_grupo_4"),
        "0": (MENSAJE_DESPEDIDA, "inicio"),
    }
    return mapping.get(selection_key, ("Opción no válida.", "menu_grupos"))

def handle_tema_selection(grupo: int, selection_key: str) -> Tuple[str, str]:
    """
   manejamos la selección de temas (nivel 2).
    """
    if selection_key == "9":
        return ("", "menu_grupos")
    if selection_key == "0":
        return (MENSAJE_DESPEDIDA, "inicio")
    
    # Verificar que el tema existe
    try:
        tema_num = int(selection_key)
        contenido = obtener_contenido_tema(grupo, tema_num)
        
        if contenido:
            return ("", f"preguntas_grupo_{grupo}_tema_{tema_num}")
        else:
            return ("Tema no válido.", f"tema_grupo_{grupo}")
    except (ValueError, TypeError):
        return ("Opción no válida.", f"tema_grupo_{grupo}")

def handle_pregunta_selection(grupo: int, tema: int, selection_key: str) -> Tuple[str, str]:
    """
   manejamos la selección de preguntas (nivel 3).
    """
    if selection_key == "9":
        return ("", f"tema_grupo_{grupo}")
    if selection_key == "0":
        return ("Sesión finalizada. Gracias por utilizar el asistente SENA CIMM. 👋\n\nEscribe *hola* para volver a iniciar.", "inicio")
    
    # Obtener respuesta
    respuesta = obtener_respuesta(grupo, tema, selection_key)
    
    # Permanecer en el mismo menú de preguntas
    return (respuesta, f"preguntas_grupo_{grupo}_tema_{tema}")