# Plan de Pruebas - Chatbot WhatsApp SENA CIMM

## Información del Documento
- **Versión**: 1.0
- **Fecha**: 27 de diciembre de 2025
- **Autor**: Equipo de Desarrollo
- **Proyecto**: Chatbot WhatsApp SENA CIMM
- **Propósito**: Definir la estrategia y alcance de las pruebas del sistema

## 1. Introducción

### 1.1 Propósito
Este plan de pruebas describe la estrategia, alcance, recursos y cronograma para las pruebas del chatbot WhatsApp del Centro de Servicios Empresariales del SENA CIMM. El objetivo es asegurar la calidad, funcionalidad y confiabilidad del sistema antes de su despliegue en producción.

### 1.2 Alcance
El plan cubre todas las funcionalidades del chatbot, incluyendo:
- Procesamiento de mensajes entrantes
- Lógica de navegación por menús
- Recuperación de contenido informativo
- Gestión de sesiones y timeouts
- Integración con Twilio WhatsApp API
- Conexión a base de datos PostgreSQL

### 1.3 Referencias
- Documento de Requisitos Funcionales
- Especificaciones de la API de Twilio
- Manual de Usuario del Chatbot

## 2. Estrategia de Pruebas

### 2.1 Niveles de Pruebas
- **Pruebas Unitarias**: Validación de funciones individuales
- **Pruebas de Integración**: Verificación de interacción entre módulos
- **Pruebas Funcionales**: Validación de funcionalidades end-to-end
- **Pruebas de Rendimiento**: Evaluación bajo carga
- **Pruebas de Usabilidad**: Validación de experiencia de usuario

### 2.2 Tipos de Pruebas
- **Pruebas de Caja Negra**: Basadas en especificaciones
- **Pruebas de Caja Blanca**: Basadas en código
- **Pruebas de Regresión**: Verificación de funcionalidades existentes
- **Pruebas de Exploración**: Pruebas ad-hoc

### 2.3 Entornos de Prueba
- **Desarrollo**: Para pruebas unitarias e integración
- **Staging**: Para pruebas funcionales y de rendimiento
- **Producción**: Para pruebas de aceptación

## 3. Alcance de las Pruebas

### 3.1 Funcionalidades a Probar
1. **Recepción de Mensajes**
   - Procesamiento correcto de mensajes entrantes
   - Validación de formato y contenido

2. **Navegación por Menús**
   - Menús principales (grupos)
   - Submenús (temas)
   - Selección de preguntas

3. **Recuperación de Contenido**
   - Obtención de información por tema
   - Formateo correcto de respuestas
   - Manejo de contenido no encontrado

4. **Gestión de Sesiones**
   - Control de timeouts
   - Limpieza de sesiones inactivas
   - Registro de actividad de usuarios

5. **Integración con Twilio**
   - Envío y recepción de mensajes
   - Manejo de webhooks
   - Procesamiento de respuestas

6. **Base de Datos**
   - Conexiones seguras
   - Consultas y actualizaciones
   - Manejo de errores de BD

### 3.2 Funcionalidades Fuera de Alcance
- Pruebas de seguridad avanzadas (penetration testing)
- Pruebas de carga masiva (>1000 usuarios concurrentes)
- Pruebas de compatibilidad con versiones antiguas de WhatsApp

## 4. Recursos Necesarios

### 4.1 Recursos Humanos
- **Tester Principal**: 1 desarrollador QA
- **Desarrolladores**: 2 para soporte técnico
- **Usuario de Negocio**: 1 para validación funcional

### 4.2 Recursos Técnicos
- **Entorno de Desarrollo**: PC con Python 3.8+, VS Code
- **Entorno Staging**: Servidor con Ubuntu, PostgreSQL, Nginx
- **Herramientas**:
  - unittest/pytest para pruebas unitarias
  - Postman para pruebas de API
  - JMeter para pruebas de rendimiento
  - Selenium para pruebas de UI (si aplica)

### 4.3 Datos de Prueba
- Números de teléfono de prueba (sandbox Twilio)
- Base de datos de prueba con datos ficticios
- Casos de uso reales del SENA CIMM

## 5. Cronograma

### 5.1 Fases de Pruebas
1. **Fase 1: Pruebas Unitarias** (Semana 1)
   - Desarrollo de casos de prueba
   - Ejecución y corrección

2. **Fase 2: Pruebas de Integración** (Semana 2)
   - Pruebas entre módulos
   - Validación de interfaces

3. **Fase 3: Pruebas Funcionales** (Semana 3)
   - Pruebas end-to-end
   - Validación con usuarios

4. **Fase 4: Pruebas de Rendimiento** (Semana 4)
   - Pruebas de carga
   - Optimización

5. **Fase 5: Pruebas de Aceptación** (Semana 5)
   - Validación final
   - Aprobación para producción

### 5.2 Hitos
- **Inicio**: 28 de diciembre de 2025
- **Finalización**: 31 de enero de 2026
- **Despliegue**: 1 de febrero de 2026

## 6. Criterios de Aceptación

### 6.1 Criterios de Éxito
- **Cobertura de Código**: Mínimo 80%
- **Tasa de Éxito de Pruebas**: Mínimo 95%
- **Tiempo de Respuesta**: Máximo 3 segundos por mensaje
- **Disponibilidad**: 99.5% uptime

### 6.2 Criterios de Suspensión
- Más de 5 bugs críticos abiertos
- Fallo en pruebas de seguridad
- Problemas de rendimiento no resueltos

### 6.3 Criterios de Reanudación
- Corrección de bugs críticos
- Actualización de código con fixes
- Re-ejecución exitosa de pruebas suspendidas

## 7. Riesgos y Mitigación

### 7.1 Riesgos Identificados
1. **Dependencia de Twilio**: Posibles cambios en API
   - **Mitigación**: Monitoreo de documentación, pruebas regulares

2. **Volumen de Usuarios**: Crecimiento inesperado
   - **Mitigación**: Diseño escalable, monitoreo de métricas

3. **Datos Sensibles**: Información de usuarios
   - **Mitigación**: Encriptación, cumplimiento GDPR

4. **Disponibilidad de Recursos**: Falta de testers
   - **Mitigación**: Plan de contingencia, capacitación

### 7.2 Plan de Contingencia
- Pruebas automatizadas para regresión rápida
- Documentación detallada para handover
- Backup de entornos de prueba

## 8. Métricas y Reportes

### 8.1 Métricas a Recopilar
- Número de casos de prueba ejecutados
- Tasa de defectos encontrados
- Tiempo de resolución de bugs
- Cobertura de pruebas
- Tiempo de respuesta del sistema

### 8.2 Reportes
- **Diario**: Estado de pruebas, bugs encontrados
- **Semanal**: Progreso general, métricas
- **Final**: Resumen completo, recomendaciones

## 9. Aprobaciones

| Rol | Nombre | Firma | Fecha |
|-----|--------|-------|-------|
| Tester Principal | [Nombre] | | |
| Desarrollador Líder | [Nombre] | | |
| Usuario de Negocio | [Nombre] | | |

## 10. Anexos

### 10.1 Casos de Prueba Detallados
- Ver documento separado: `casos_prueba_detallados.md`

### 10.2 Matriz de Trazabilidad
- Ver documento separado: `matriz_trazabilidad.md`

### 10.3 Lista de Verificación
- Ver documento separado: `checklist_pruebas.md`</content>
<parameter name="filePath">c:\Users\perez\chatbot_whatsapp\plan_pruebas.md