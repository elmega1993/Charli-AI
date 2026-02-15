# 🧠 MEMORY.md - Estado del Sistema Charli

> Última actualización: 2026-02-14 16:30

---

## 📊 SISTEMA - Estado Actual

### Hardware
- GPU: NVIDIA RTX 5070 (12GB)
- CPU Temp: ~28°C

### Software Stack
- Dashboard: Charli v4.0 Terminal Industrial Edition
- OpenClaw: 11 modelos configurados (MiniMax M2.1 primary)
- Context Management: Scripts listos (compressor, monitor, trim)

---

## 🎯 PROYECTOS ACTIVOS

1. **Context Management** - ⏳ UI + daemon pendiente
2. **Dashboard Charli v6.1** - ✅ Funcional (Python) - Será reemplazado
3. **Dashboard 0xChris (React)** - 🔄 BASE ELEGIDA - Clonar y extender con Tools
4. **SOUL/IDENTITY** - ✅ Completo

---

## 📚 RECURSOS EXTERNOS

### GitHub Repos
- **OpenClaw original:** github.com/openclaw/openclaw
- **Dashboard 0xChris (React):** github.com/0xChris-Defi/openclaw-dashboard ← BASE PARA NUEVO DASHBOARD
  - Tech: React 19 + Tailwind + shadcn/ui + tRPC + MySQL
  - Features: Chatbox, Gateway management, Multi-channel, Model config
  - **Plan:** Clonar y agregar pestaña "Herramientas" con scripts propios

---

## 🔧 ÚLTIMAS DECISIONES

### 2026-02-14
- Scheduler bug #10788 fixed: `nextRunAtMs` ahora verifica si está en el futuro
- Fix aplicado en `/home/alan/openclaw/openclaw-main/src/cron/schedule.ts`
- Build recompilada y gateway reiniciado

---

## 📝 TAREAS PENDIENTES

1. [ ] Probar context_compressor.py
2. [ ] Integrar Context Management UI al dashboard
3. [ ] Verificar scheduler funciona después del fix

---

## 🐛 PROBLEMAS CONOCIDOS

- OpenClaw context growth (0→200k tokens en 2-3h) - Scripts de compression listos

---

## 📚 NOTAS

- 4 caracteres ≈ 1 token
- MiniMax M2.1 funciona bien como modelo principal

---

Próxima revisión: Cuando se complete Context Management

---

## 🚀 Sesión 2026-02-14 (Tarde)

### ✅ Logros
- [x] Scheduler bug #10788 fixed: nextRunAtMs ahora verifica si está en el futuro
- [x] Dashboard actualizado a v6.1 Modular con tabs nuevas (Status, Logs, Crons)
- [x] Status tab ahora muestra métricas reales de OpenClaw (tokens, modelo)
- [x] Fixed 3D Studio tab: script correcto (3d-auto-studio.py) y resolución (2060x2060)
- [x] Logs tab agregada con filtros y errores destacados
- [x] Crons tab agregada para gestionar jobs desde el dashboard
- [x] Corregido metrics_history.json corrupto (resetiado)
- [x] Corregido cálculo de contexto: lee de sessions.json, no estima

### 📁 Archivos Nuevos
- /home/alan/Descargas/modular-dashboard/charli_modular_dashboard.py - Dashboard v6.1
- /home/alan/Descargas/scheduler/ - Fix para scheduler bug

### 💡 Decisiones
- Usar sesiones.json para métricas de contexto en lugar de estimar por tamaño de archivos
- Dashboard v6.1 con tabs modulares para mejor organización
- Nuevo dashboard: clonar 0xChris-Defi/openclaw-dashboard como base (React + shadcn/ui)
- TrustClaw descartado (solo fue prueba)
- APIs centralizadas bajo charli.ade.corp@gmail.com

### 🔜 Próximos Pasos
- [ ] Probar context_compressor.py
- [ ] Verificar scheduler funciona correctamente post-fix
- [ ] Clonar dashboard 0xChris y agregar pestaña "Herramientas" (3D Auto Studio, Image Gen, etc.)
- [ ] Investigar/evaluar Composio para integraciones (Notion, Drive, GitHub)
- [ ] Crear cuentas APIs con Gmail (Claude, Gemini, OpenAI)
- [ ] Crear sub-agente "ClaudeConsultor" en OpenClaw (para reasoning avanzado, no uso daily)
