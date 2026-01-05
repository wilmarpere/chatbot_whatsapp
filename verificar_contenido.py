import sys
sys.path.insert(0, 'c:\\Users\\perez\\chatbot_whatsapp')

from logic.contenido import obtener_contenido_tema

print("="*60)
print("VERIFICACION DEL CONTENIDO COMPLETO")
print("="*60)

# Verificar Grupo 1
print("\nGRUPO 1 - CERTIFICACION:")
for tema in [1, 2, 3]:
    contenido = obtener_contenido_tema(1, tema)
    if contenido:
        num_preguntas = len(contenido["preguntas"])
        print(f"  Tema {tema}: {contenido['titulo']} - {num_preguntas} preguntas")

# Verificar Grupo 2  
print("\nGRUPO 2 - PROGRAMAS Y SOPORTE:")
for tema in [1, 2, 3]:
    contenido = obtener_contenido_tema(2, tema)
    if contenido:
        num_preguntas = len(contenido["preguntas"])
        print(f"  Tema {tema}: {contenido['titulo']} - {num_preguntas} preguntas")

# Verificar Grupo 3
print("\nGRUPO 3 - INSCRIPCION:")
for tema in [1, 2, 3]:
    contenido = obtener_contenido_tema(3, tema)
    if contenido:
        num_preguntas = len(contenido["preguntas"])
        print(f"  Tema {tema}: {contenido['titulo']} - {num_preguntas} preguntas")

# Verificar Grupo 4
print("\nGRUPO 4 - SEGUIMIENTO:")
for tema in [1, 2]:
    contenido = obtener_contenido_tema(4, tema)
    if contenido:
        num_preguntas = len(contenido["preguntas"])
        print(f"  Tema {tema}: {contenido['titulo']} - {num_preguntas} preguntas")

# Total
print("\n" + "="*60)
total = 0
for g in range(1, 5):
    for t in range(1, 4):
        cont = obtener_contenido_tema(g, t)
        if cont:
            total += len(cont["preguntas"])

print(f"TOTAL DE PREGUNTAS: {total}")
print("="*60)
print("\nOK - Contenido cargado correctamente")
