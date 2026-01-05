# logic/bot_logic.py
"""
Orquestador del chatbot con navegación en TRES niveles:
- Nivel 1: Menú de grupos (4 grupos)
- Nivel 2: Submenús por grupo (temas)
- Nivel 3: Preguntas por tema

Flujo:
  1) Saludo y solicitud de documento (desde logic.inicio)
  2) Validación en BD
  3) Menú de grupos (nivel 1)
  4) Submenús de temas (nivel 2)
  5) Menú de preguntas (nivel 3)
  6) Respuestas con opción de ver más preguntas
  7) '9' vuelve al nivel anterior, '0' cierra sesión
  8) 'menu' o 'menú' vuelve al menú principal
"""

from typing import Dict
import re

from logic.inicio import iniciar_conversacion, procesar_documento, user_data
from logic.contenido import obtener_contenido_tema
from logic.error_handler import (
    normalizar_comando,
    generar_mensaje_error_contextual,
    generar_ayuda_contextual,
    validar_numero_documento,
)
from logic.timeout_manager import (
    registrar_actividad,
    verificar_timeout,
    limpiar_actividad,
    generar_mensaje_timeout,
)
from logic.menus import (
    # Menú de grupos (nivel 1)
    menu_grupos_pretty,
    # Submenús por grupo (nivel 2)
    submenu_grupo_1_pretty,
    submenu_grupo_2_pretty,
    submenu_grupo_3_pretty,
    submenu_grupo_4_pretty,
    # Menú de preguntas (nivel 3)
    menu_preguntas_pretty,
    # Render y parser
    render_menu_pretty,
    parse_menu_selection_numeric,
    # Handlers de navegación
    handle_grupos_selection,
    handle_tema_selection,
    handle_pregunta_selection,
    # Emojis
    NUM_TO_EMOJI,
)


estado_usuario: Dict[str, str] = {}


def _reset_session(sender: str) -> None:
    """
    Limpia el estado y los datos del usuario (para '0' = Salir).
    """
    try:
        estado_usuario.pop(sender, None)
        user_data.pop(sender, None)
        limpiar_actividad(sender)
    except Exception:
        pass


def _render_menu_grupos(sender: str) -> str:
    """
    Renderiza el menú de grupos (nivel 1) para el usuario actual.
    Incluye saludo con nombre si está registrado.
    """
    info = user_data.get(sender, {})
    registrado = info.get("registrado") == "1"
    nombre = info.get("nombre") or None
    return render_menu_pretty(menu_grupos_pretty(nombre=nombre, registrado=registrado))


def handle_message(msg: str, sender: str) -> str:
    """
    Función principal que procesa cada mensaje del usuario.
    """
    mensaje = (msg or "").strip()
    estado = estado_usuario.get(sender)
    
    # Verificar timeout (5 minutos de inactividad)
    if estado and verificar_timeout(sender):
        # Sesión expirada por inactividad
        _reset_session(sender)
        limpiar_actividad(sender)
        return generar_mensaje_timeout()
    
    # Registrar actividad actual
    registrar_actividad(sender)
    
    # Normalizar comando para detectar variaciones
    comando_normalizado = normalizar_comando(mensaje)
    
    # Comando de ayuda
    if comando_normalizado == "ayuda":
        return generar_ayuda_contextual(estado or "inicio")

    # Comando rápido para re-mostrar el menú
    if comando_normalizado == "menu":
        # Si no ha iniciado, empieza
        if not estado:
            return iniciar_conversacion(estado_usuario, sender)
        
        # Si está en el nivel de preguntas, mostrar el menú de preguntas
        if estado and estado.startswith("preguntas_"):
            match = re.match(r"preguntas_grupo_(\d+)_tema_(\d+)", estado)
            if match:
                grupo = int(match.group(1))
                tema = int(match.group(2))
                return render_menu_pretty(menu_preguntas_pretty(grupo, tema))
        
        # En cualquier otro caso, mostrar menú de grupos
        estado_usuario[sender] = "menu_grupos"
        return _render_menu_grupos(sender)

    # 1) Primer mensaje → bienvenida y pedir documento
    if not estado:
        return iniciar_conversacion(estado_usuario, sender)

    # 2) Esperando documento → validar y luego mostrar menú de grupos
    if estado == "esperando_documento":
        # Validar formato del documento
        es_valido, resultado = validar_numero_documento(mensaje)
        
        if not es_valido:
            # resultado contiene el mensaje de error
            return f"⚠️ {resultado}\n\n📝 *Ejemplo correcto:* 123456789"
        
        # resultado contiene el documento limpio
        documento_limpio = resultado
        
        # Procesa documento (logic.inicio gestiona user_data: nombre, registrado, etc.)
        texto = procesar_documento(estado_usuario, sender, documento_limpio)

        # Ir al menú de grupos (nivel 1)
        estado_usuario[sender] = "menu_grupos"
        menu_text = _render_menu_grupos(sender)
        return f"{texto}\n\n{menu_text}"

    # ==========================================================
    # NIVEL 1: Menú de Grupos
    # ==========================================================
    if estado == "menu_grupos":
        info = user_data.get(sender, {})
        registrado = info.get("registrado") == "1"
        nombre = info.get("nombre") or None

        current_menu = menu_grupos_pretty(nombre=nombre, registrado=registrado)
        selection_key = parse_menu_selection_numeric(comando_normalizado, current_menu)

        if not selection_key:
            error_msg = generar_mensaje_error_contextual(estado, mensaje)
            return f"{error_msg}\n\n{render_menu_pretty(current_menu)}"

        texto, next_state = handle_grupos_selection(selection_key, registrado=registrado)

        # Cerrar sesión
        if next_state == "inicio":
            _reset_session(sender)
            return texto

        # Ir a submenú correspondiente (nivel 2)
        estado_usuario[sender] = next_state
        
        if next_state == "tema_grupo_1":
            return render_menu_pretty(submenu_grupo_1_pretty())
        if next_state == "tema_grupo_2":
            return render_menu_pretty(submenu_grupo_2_pretty())
        if next_state == "tema_grupo_3":
            return render_menu_pretty(submenu_grupo_3_pretty())
        if next_state == "tema_grupo_4":
            return render_menu_pretty(submenu_grupo_4_pretty())

        # Fallback
        estado_usuario[sender] = "menu_grupos"
        return f"{texto}\n\n{_render_menu_grupos(sender)}"

    # NIVEL 2: Submenús de Temas (Grupo 1)
   
    if estado == "tema_grupo_1":
        current_menu = submenu_grupo_1_pretty()
        selection_key = parse_menu_selection_numeric(mensaje, current_menu)
        
        if not selection_key:
            aviso = "⚠️ Opción no válida. Escribe el número de la opción."
            return f"{aviso}\n\n{render_menu_pretty(current_menu)}"

        texto, next_state = handle_tema_selection(grupo=1, selection_key=selection_key)
        
        # Volver al menú principal
        if next_state == "menu_grupos":
            estado_usuario[sender] = "menu_grupos"
            return _render_menu_grupos(sender)
        
        # Cerrar sesión
        if next_state == "inicio":
            _reset_session(sender)
            return texto
        
        # Ir a menú de preguntas (nivel 3)
        if next_state.startswith("preguntas_"):
            estado_usuario[sender] = next_state
            # Extraer grupo y tema del estado
            match = re.match(r"preguntas_grupo_(\d+)_tema_(\d+)", next_state)
            if match:
                grupo = int(match.group(1))
                tema = int(match.group(2))
                return render_menu_pretty(menu_preguntas_pretty(grupo, tema))
        
        # Permanecer en el mismo nivel
        estado_usuario[sender] = "tema_grupo_1"
        return f"{texto}\n\n{render_menu_pretty(current_menu)}"

   
    # NIVEL 2: Submenús de Temas (Grupo 2)
  
    if estado == "tema_grupo_2":
        current_menu = submenu_grupo_2_pretty()
        selection_key = parse_menu_selection_numeric(mensaje, current_menu)
        
        if not selection_key:
            aviso = "⚠️ Opción no válida. Escribe el número de la opción."
            return f"{aviso}\n\n{render_menu_pretty(current_menu)}"

        texto, next_state = handle_tema_selection(grupo=2, selection_key=selection_key)
        
        if next_state == "menu_grupos":
            estado_usuario[sender] = "menu_grupos"
            return _render_menu_grupos(sender)
        
        if next_state == "inicio":
            _reset_session(sender)
            return texto
        
        if next_state.startswith("preguntas_"):
            estado_usuario[sender] = next_state
            match = re.match(r"preguntas_grupo_(\d+)_tema_(\d+)", next_state)
            if match:
                grupo = int(match.group(1))
                tema = int(match.group(2))
                return render_menu_pretty(menu_preguntas_pretty(grupo, tema))
        
        estado_usuario[sender] = "tema_grupo_2"
        return f"{texto}\n\n{render_menu_pretty(current_menu)}"

    
    # NIVEL 2: Submenús de Temas (Grupo 3)
   
    if estado == "tema_grupo_3":
        current_menu = submenu_grupo_3_pretty()
        selection_key = parse_menu_selection_numeric(mensaje, current_menu)
        
        if not selection_key:
            aviso = "⚠️ Opción no válida. Escribe el número de la opción."
            return f"{aviso}\n\n{render_menu_pretty(current_menu)}"

        texto, next_state = handle_tema_selection(grupo=3, selection_key=selection_key)
        
        if next_state == "menu_grupos":
            estado_usuario[sender] = "menu_grupos"
            return _render_menu_grupos(sender)
        
        if next_state == "inicio":
            _reset_session(sender)
            return texto
        
        if next_state.startswith("preguntas_"):
            estado_usuario[sender] = next_state
            match = re.match(r"preguntas_grupo_(\d+)_tema_(\d+)", next_state)
            if match:
                grupo = int(match.group(1))
                tema = int(match.group(2))
                return render_menu_pretty(menu_preguntas_pretty(grupo, tema))
        
        estado_usuario[sender] = "tema_grupo_3"
        return f"{texto}\n\n{render_menu_pretty(current_menu)}"

  
    # NIVEL 2: Submenús de Temas (Grupo 4)
    
    if estado == "tema_grupo_4":
        current_menu = submenu_grupo_4_pretty()
        selection_key = parse_menu_selection_numeric(mensaje, current_menu)
        
        if not selection_key:
            aviso = "⚠️ Opción no válida. Escribe el número de la opción."
            return f"{aviso}\n\n{render_menu_pretty(current_menu)}"

        texto, next_state = handle_tema_selection(grupo=4, selection_key=selection_key)
        
        if next_state == "menu_grupos":
            estado_usuario[sender] = "menu_grupos"
            return _render_menu_grupos(sender)
        
        if next_state == "inicio":
            _reset_session(sender)
            return texto
        
        if next_state.startswith("preguntas_"):
            estado_usuario[sender] = next_state
            match = re.match(r"preguntas_grupo_(\d+)_tema_(\d+)", next_state)
            if match:
                grupo = int(match.group(1))
                tema = int(match.group(2))
                return render_menu_pretty(menu_preguntas_pretty(grupo, tema))
        
        estado_usuario[sender] = "tema_grupo_4"
        return f"{texto}\n\n{render_menu_pretty(current_menu)}"

    
    # NIVEL 3: Menú de Preguntas
   
    # Detectar estados de tipo "preguntas_grupo_X_tema_Y"
    if estado and estado.startswith("preguntas_"):
        match = re.match(r"preguntas_grupo_(\d+)_tema_(\d+)", estado)
        if match:
            grupo = int(match.group(1))
            tema = int(match.group(2))
            
            current_menu = menu_preguntas_pretty(grupo, tema)
            selection_key = parse_menu_selection_numeric(mensaje, current_menu)
            
            if not selection_key:
                aviso = "⚠️ Opción no válida. Escribe el número de la opción."
                return f"{aviso}\n\n{render_menu_pretty(current_menu)}"
            
            texto, next_state = handle_pregunta_selection(grupo, tema, selection_key)
            
            # Volver al submenú de temas
            if next_state == f"tema_grupo_{grupo}":
                estado_usuario[sender] = next_state
                if grupo == 1:
                    return render_menu_pretty(submenu_grupo_1_pretty())
                if grupo == 2:
                    return render_menu_pretty(submenu_grupo_2_pretty())
                if grupo == 3:
                    return render_menu_pretty(submenu_grupo_3_pretty())
                if grupo == 4:
                    return render_menu_pretty(submenu_grupo_4_pretty())
            
            # Cerrar sesión
            if next_state == "inicio":
                _reset_session(sender)
                return texto
            
           
            estado_usuario[sender] = next_state
            
           
            if texto and selection_key not in ["0", "9"]:
              
                contenido_tema = obtener_contenido_tema(grupo, tema)
                titulo_tema = contenido_tema.get("titulo", "este tema") if contenido_tema else "este tema"
                
                
                mensaje_contextual = f"💬 ¿Necesitas más información sobre {titulo_tema.lower()}?"
                
              
                current_menu_data = menu_preguntas_pretty(grupo, tema)
                options = current_menu_data.get("options", [])
                
                
                menu_simple = [f"{mensaje_contextual}", "Selecciona una opción:", ""]
                for opt in options:
                    key = str(opt.get("key", "")).strip()
                    label = opt.get("label", "").strip()
                    emoji = NUM_TO_EMOJI.get(key, key)
                    menu_simple.append(f"{emoji} {label}")
                
                menu_text = "\n".join(menu_simple)
                separador = f"\n\n{'─' * 35}\n"
                
                return f"{texto}{separador}{menu_text}"
            
            # Si es navegación, mostrar el menú correspondiente
            menu_text = render_menu_pretty(current_menu)
            return f"{texto}\n\n{menu_text}" if texto else menu_text

    # Fallback (estado desconocido): reiniciar
    _reset_session(sender)
    return "Lo siento, hubo un error. Escribe *hola* para iniciar nuevamente"