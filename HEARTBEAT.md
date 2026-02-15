# HEARTBEAT - Actualización automática de memoria

## Función
Este heartbeat revisa los logros y avances de la sesión y los registra en MEMORY.md automáticamente.

## Proceso
1. Al inicio de cada sesión importante, el agente identifica:
   - Goals completados
   - Archivos/configuraciones nuevas creadas
   - Decisiones importantes tomadas
   - Problemas resueltos
   - Próximos pasos

2. Registra en la sección "## 🚀 Sesión Actual" de MEMORY.md con:
   - Fecha
   - Logros obtenidos
   - Archivos nuevos
   - Decisiones clave
   - Pendientes para continuar

## Formato de registro en MEMORY.md
```markdown
## 🚀 Sesión [FECHA]

### ✅ Logros
- [ ] [descripción del logro]

### 📁 Archivos Nuevos
- [ruta] - [descripción]

### 💡 Decisiones
- [descripción]

### 🔜 Próximos Pasos
- [ ] [tarea pendiente]
```

## Objetivos de tracking
- Mantener visibilidad del progreso
- No perder contexto entre sesiones
- Facilitar retrospettiva de trabajo
