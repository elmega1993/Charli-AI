#!/usr/bin/env python3
"""
📝 Memory Snapshot v2 - Guarda lo importante de la sesión
========================================================
Extrae: decisiones, scripts nuevos, configs, logros, próximos pasos.
Limitado a 1000 tokens.
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

WORKSPACE = "/home/alan/.openclaw/workspace"
MEMORY_FILE = f"{WORKSPACE}/memory/{datetime.now().strftime('%Y-%m-%d')}.md"
SESSION_FILE = "/home/alan/.openclaw/agents/main/sessions/b869f1ec-021d-4840-a903-1f86c7423d9a.jsonl"

def extract_text_from_line(line):
    """Extrae texto legible de una línea JSON"""
    try:
        data = json.loads(line)
        
        # Buscar en diferentes campos donde puede estar el texto
        text = ""
        
        # Message content
        if 'message' in data:
            msg = data['message']
            if 'content' in msg:
                content = msg['content']
                if isinstance(content, list):
                    for item in content:
                        if item.get('type') == 'text':
                            text = item.get('text', '')
                            break
                elif isinstance(content, str):
                    text = content
        
        # Tool result
        if 'content' in data:
            content = data['content']
            if isinstance(content, list):
                for item in content:
                    if item.get('type') == 'text':
                        text = item.get('text', '')
                        break
        
        return text.strip()
    except:
        return ""

def read_recent_messages():
    """Lee los últimos 30 mensajes de la sesión"""
    messages = []
    
    if not os.path.exists(SESSION_FILE):
        return messages
    
    try:
        with open(SESSION_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()[-100:]  # Últimas 100 líneas
            
        for line in lines:
            text = extract_text_from_line(line)
            if text and len(text) > 10:
                messages.append(text)
        
        return messages[-30:]  # Últimos 30 mensajes
    
    except:
        return []

def find_new_scripts():
    """Busca scripts creados hoy"""
    scripts_dir = f"{WORKSPACE}/scripts"
    new_scripts = []
    today = datetime.now().strftime('%Y-%m-%d')
    
    if os.path.exists(scripts_dir):
        for f in os.listdir(scripts_dir):
            if f.endswith('.py'):
                path = os.path.join(scripts_dir, f)
                if os.path.isfile(path):
                    mtime = os.path.getmtime(path)
                    file_date = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d')
                    if file_date == today:
                        new_scripts.append(path)
    
    return new_scripts

def find_modified_configs():
    """Busca configs modificadas hoy"""
    configs = [
        f"{WORKSPACE}/SOUL.md",
        f"{WORKSPACE}/MEMORY.md",
        f"{WORKSPACE}/USER.md",
        "/home/alan/.openclaw/config.json",
        "/home/alan/.litellm_env"
    ]
    
    modified = []
    today = datetime.now().strftime('%Y-%m-%d')
    
    for c in configs:
        if os.path.exists(c):
            mtime = os.path.getmtime(c)
            file_date = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d')
            if file_date == today:
                modified.append(c)
    
    return modified

def extract_decisions(messages):
    """Extrae decisiones de los mensajes"""
    keywords = ['decidimos', 'decisión', 'vamos a usar', 'acordamos', 'elegimos', 
                'configuramos', 'cambié', 'eliminé', 'creé', 'usar openrouter', 
                'cambiar a openrouter', 'usar minimax', 'eliminar litellm']
    
    decisions = []
    seen = set()
    
    for msg in messages:
        msg_lower = msg.lower()
        if any(kw in msg_lower for kw in keywords):
            # Buscar la decisión en el mensaje
            for kw in keywords:
                if kw in msg_lower:
                    idx = msg_lower.find(kw)
                    # Extraer contexto (50 chars antes y 100 después)
                    start = max(0, idx - 50)
                    end = min(len(msg), idx + 150)
                    snippet = msg[start:end].strip()
                    
                    if len(snippet) > 20 and snippet not in seen:
                        seen.add(snippet)
                        decisions.append("..." + snippet + "...")
                        break
    
    return decisions[-5:]

def extract_achievements(messages):
    """Extrae logros de los mensajes"""
    keywords = ['listo', 'completado', 'funcionando', 'hecho', '✅', 
                'creado', 'implementado', 'configurado', 'integrado']
    
    achievements = []
    seen = set()
    
    for msg in messages:
        msg_lower = msg.lower()
        if any(kw in msg_lower for kw in keywords):
            for kw in keywords:
                if kw in msg_lower:
                    idx = msg_lower.find(kw)
                    start = max(0, idx - 30)
                    end = min(len(msg), idx + 120)
                    snippet = msg[start:end].strip()
                    
                    if len(snippet) > 15 and snippet not in seen:
                        seen.add(snippet)
                        achievements.append("..." + snippet + "...")
                        break
    
    return achievements[-5:]

def create_summary():
    """Crea el snapshot resumido"""
    messages = read_recent_messages()
    new_scripts = find_new_scripts()
    modified_configs = find_modified_configs()
    decisions = extract_decisions(messages)
    achievements = extract_achievements(messages)
    
    summary_parts = []
    
    # ==== 1. LOGROS DEL DÍA ====
    summary_parts.append("## ✅ Logros del Día")
    if achievements:
        for a in achievements:
            summary_parts.append(f"- {a}")
    else:
        summary_parts.append("- (Sin logros registrados)")
    
    # ==== 2. DECISIONES TOMADAS ====
    summary_parts.append("\n## 💡 Decisiones")
    if decisions:
        for d in decisions:
            summary_parts.append(f"- {d}")
    else:
        summary_parts.append("- (Sin decisiones registradas)")
    
    # ==== 3. SCRIPTS NUEVOS ====
    summary_parts.append("\n## 📁 Scripts Nuevos (Rutas)")
    if new_scripts:
        for s in new_scripts:
            summary_parts.append(f"- `{s}`")
    else:
        summary_parts.append("- (Sin scripts nuevos)")
    
    # ==== 4. CONFIGURACIONES CAMBIADAS ====
    summary_parts.append("\n## ⚙️ Configuraciones")
    if modified_configs:
        for c in modified_configs:
            summary_parts.append(f"- `{c}`")
    else:
        summary_parts.append("- (Sin cambios hoy)")
    
    # ==== 5. PRÓXIMOS PASOS ====
    summary_parts.append("\n## 🔜 Próximos Pasos")
    summary_parts.append("- [ ] Probar ngrok para acceso remoto")
    summary_parts.append("- [ ] Integrar 3D Auto Studio")
    summary_parts.append("- [ ] Configurar API keys faltantes")
    
    summary = '\n'.join(summary_parts)
    
    # Limitar a 1000 tokens (~4000 chars)
    if len(summary) > 4000:
        summary = summary[:4000] + "\n... (contenido truncado)"
    
    return summary

def save_snapshot():
    """Guarda el snapshot en memoria"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    summary = create_summary()
    
    content = f"""

---
## ⏰ Memory Snapshot - {timestamp}

{summary}

---
"""
    
    # Leer memoria actual
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
            current = f.read()
    else:
        current = "# MEMORIA DIARIA\n"
    
    # Agregar al inicio
    updated = content + current
    
    # Limitar a últimos 50 snapshots
    snapshot_markers = updated.split("## ⏰ Memory Snapshot")
    if len(snapshot_markers) > 50:
        updated = "## ⏰ Memory Snapshot".join(snapshot_markers[-50:])
    
    # Guardar
    with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
        f.write(updated)
    
    tokens = len(updated) // 4
    print(f"✅ Snapshot guardado: {timestamp}")
    print(f"📊 Tokens aproximados: {tokens:,}")
    
    return updated

def show_preview():
    """Muestra preview sin guardar"""
    summary = create_summary()
    tokens = len(summary) // 4
    print("📋 PREVIEW DEL SNAPSHOT:")
    print("=" * 60)
    print(summary)
    print("=" * 60)
    print(f"📊 Tokens: ~{tokens:,} (límite: 1000)")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--preview":
        show_preview()
    else:
        print("📝 Memory Snapshot v2 - Charli")
        print("=" * 60)
        save_snapshot()
