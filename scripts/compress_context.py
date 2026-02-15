#!/usr/bin/env python3
"""
🗜️ Context Compressor - Comprime el contexto para reducir tokens
================================================================
Reduce el tamaño de MEMORY.md eliminando entradas antiguas y verbose.
"""

import os
import shutil
from datetime import datetime
from pathlib import Path

WORKSPACE = "/home/alan/.openclaw/workspace"
MEMORY_FILE = f"{WORKSPACE}/MEMORY.md"
BACKUP_DIR = f"{WORKSPACE}/context_backups"

def create_backup():
    """Crea backup antes de comprimir"""
    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = f"{BACKUP_DIR}/memory_backup_{timestamp}.md"
    shutil.copy2(MEMORY_FILE, backup_path)
    print(f"✅ Backup creado: {backup_path}")
    return backup_path

def count_tokens(text):
    """Estimación aproximada de tokens"""
    return int(len(text) / 4)

def compress_memory():
    """Comprime el archivo MEMORY.md"""
    
    if not os.path.exists(MEMORY_FILE):
        print("❌ No se encontró MEMORY.md")
        return
    
    with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    tokens_before = count_tokens(content)
    print(f"📊 Tokens antes: {tokens_before:,}")
    
    # Crear backup
    create_backup()
    
    lines = content.split('\n')
    
    # Secciones importantes a mantener
    important_sections = []
    current_section = []
    in_important = False
    
    important_markers = [
        "## 🚀 Sesión Actual",
        "## 🤖 3D AUTO STUDIO",
        "## ❌ LiteLLM",
        "## 📞 Contacto",
        "# SOUL.md",
        "# MEMORY.md"
    ]
    
    conversation_markers = [
        "[20",  # Entradas de chat con fecha
        "---"   # Separadores
    ]
    
    # Procesar línea por línea
    sections = {}
    current_key = "header"
    
    for line in lines:
        # Detectar secciones importantes
        is_header = any(line.startswith(m) for m in ["## ", "# ", "### "])
        
        if is_header:
            # Guardar sección anterior
            if current_section:
                sections[current_key] = '\n'.join(current_section)
            current_key = line.strip()
            current_section = [line]
        else:
            current_section.append(line)
    
    # Guardar última sección
    if current_section:
        sections[current_key] = '\n'.join(current_section)
    
    # Filtrar conversaciones antiguas (más de 7 días)
    filtered_sections = {}
    for key, content in sections.items():
        if "20" in key and any(date in key for date in ["2025", "2024"]):
            print(f"🗑️ Eliminando sección antigua: {key[:50]}...")
            continue
        filtered_sections[key] = content
    
    # Limitar conversaciones en Dashboard Chat
    if "Dashboard Chat" in filtered_sections:
        chat_content = filtered_sections["Dashboard Chat"]
        chat_lines = chat_content.split('\n')
        
        # Mantener solo últimas 20 conversaciones
        recent_chats = []
        chat_count = 0
        
        for line in chat_lines:
            if line.strip().startswith('[') and 'Dashboard Chat' in line:
                chat_count += 1
            
            if chat_count <= 20:
                recent_chats.append(line)
            elif line.strip() == '' and len(recent_chats) > 0 and recent_chats[-1].strip() == '':
                # Eliminar líneas vacías consecutivas al final
                continue
            else:
                recent_chats.append(line)
        
        # Eliminar marcadores de chat antiguos
        filtered_chat = []
        for line in recent_chats:
            if "Dashboard Chat" in line:
                # Solo mantener los más recientes
                filtered_chat.append(line)
            else:
                filtered_chat.append(line)
        
        filtered_sections["Dashboard Chat"] = '\n'.join(filtered_chat[:100])  # Max 100 líneas
    
    # Reconstruir archivo
    new_content = []
    
    # Mantener header y secciones importantes
    priority_order = [
        "# MEMORY.md",
        "## 🚀 Sesión Actual",
        "## 🤖 3D AUTO STUDIO",
        "## 📞 Contacto"
    ]
    
    # Agregar en orden de prioridad
    for key in priority_order:
        if key in filtered_sections:
            new_content.append(filtered_sections[key])
    
    # Agregar resto de secciones
    for key, content in filtered_sections.items():
        if key not in priority_order:
            new_content.append(content)
    
    final_content = '\n\n'.join(new_content)
    
    # Eliminar líneas vacías excesivas
    while '\n\n\n' in final_content:
        final_content = final_content.replace('\n\n\n', '\n\n')
    
    # Guardar
    with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
        f.write(final_content)
    
    tokens_after = count_tokens(final_content)
    reduction = ((tokens_before - tokens_after) / tokens_before * 100) if tokens_before > 0 else 0
    
    print(f"\n✅ Compresión completada!")
    print(f"📊 Tokens después: {tokens_after:,}")
    print(f"📉 Reducción: {reduction:.1f}%")
    print(f"📁 Backup en: {BACKUP_DIR}/")

def show_stats():
    """Muestra estadísticas del contexto"""
    if not os.path.exists(MEMORY_FILE):
        print("❌ No se encontró MEMORY.md")
        return
    
    with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    tokens = count_tokens(content)
    lines = content.count('\n')
    words = len(content.split())
    
    print("📊 Estadísticas del Contexto:")
    print(f"   Tokens: {tokens:,}")
    print(f"   Líneas: {lines:,}")
    print(f"   Palabras: {words:,}")
    
    # Contar conversaciones
    chat_count = content.count("[20")
    print(f"   Conversaciones: {chat_count}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--stats":
        show_stats()
    else:
        print("🗜️ Context Compressor - Charli")
        print("=" * 40)
        compress_memory()
