#!/usr/bin/env python3
"""
📦 Daily Backup - Respaldo de Charli
=====================================
Copia archivos importantes a /home/alan/Backup-Charli
"""

import os
import shutil
import subprocess
from datetime import datetime

WORKSPACE = "/home/alan/.openclaw/workspace"
BACKUP_DIR = "/home/alan/Backup-Charli"

def create_backup():
    """Crea un backup de los archivos importantes"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, f"backup_{timestamp}")
    
    # Crear carpeta de backup
    os.makedirs(backup_path, exist_ok=True)
    
    # Archivos/carpetas a respaldar
    items_to_backup = [
        ("workspace", WORKSPACE),
        ("Dashboard-Charli", "/home/alan/Documentos/Dashboard-Charli"),
    ]
    
    for name, source in items_to_backup:
        dest = os.path.join(backup_path, name)
        if os.path.exists(source):
            if os.path.isdir(source):
                shutil.copytree(source, dest)
            else:
                shutil.copy2(source, dest)
            print(f"✅ Copiado: {name}")
        else:
            print(f"⚠️ No encontrado: {source}")
    
    # Guardar timestamp
    with open(os.path.join(backup_path, "info.txt"), 'w') as f:
        f.write(f"Backup creado: {timestamp}\n")
        f.write(f"Archivos respaldados:\n")
        for name, _ in items_to_backup:
            f.write(f"  - {name}\n")
    
    # Limpiar backups antiguos (mantener últimos 5)
    backups = sorted([d for d in os.listdir(BACKUP_DIR) if d.startswith("backup_")])
    if len(backups) > 5:
        for old in backups[:-5]:
            old_path = os.path.join(BACKUP_DIR, old)
            shutil.rmtree(old_path)
            print(f"🗑️ Eliminado backup antiguo: {old}")
    
    print(f"\n✅ Backup completado: {backup_path}")
    return backup_path

if __name__ == "__main__":
    create_backup()
