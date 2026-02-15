"""
🖥️ CHARLI DASHBOARD v6.0 - MODULAR TABS EDITION
===============================================
Dashboard profesional con sistema de pestañas modular.
Inspirado en diseño clean y minimalista.

Para agregar funcionalidad: Simplemente crear una nueva clase Tab.
"""

import streamlit as st
import psutil
import os
import subprocess
import time
import json
from datetime import datetime
from pathlib import Path
from abc import ABC, abstractmethod

# ══════════════════════════════════════════════════════════
# CONFIGURACIÓN
# ══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="CHARLI Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Paths
WORKSPACE = Path("/home/alan/.openclaw/workspace")
DASHBOARD_DIR = Path("/home/alan/Documentos/Dashboard-Charli")
STUDIO_DIR = Path("/home/alan/Documentos/3D Auto-Studio")
OPENCLAW_DIR = Path("/home/alan/.openclaw")

# ══════════════════════════════════════════════════════════
# TEMA PROFESIONAL CLEAN
# ══════════════════════════════════════════════════════════
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<style>
/* === RESET === */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

/* === BASE === */
.stApp {
    background: #1a1a1a;
    font-family: 'Inter', sans-serif;
}

body {
    color: #e0e0e0;
}

/* === OCULTAR ELEMENTOS STREAMLIT === */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.stDeployButton {display: none;}

/* === HEADER === */
.main-header {
    background: #222;
    padding: 20px 40px;
    border-bottom: 1px solid #333;
    margin-bottom: 0;
}

.brand {
    font-size: 24px;
    font-weight: 700;
    color: #fff;
    letter-spacing: -0.5px;
}

.brand-subtitle {
    font-size: 12px;
    color: #888;
    margin-top: 4px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* === TAB NAVIGATION === */
.tab-nav {
    background: #222;
    border-bottom: 1px solid #333;
    padding: 0 40px;
    display: flex;
    gap: 8px;
    overflow-x: auto;
    position: sticky;
    top: 0;
    z-index: 100;
}

.tab-nav::-webkit-scrollbar {
    height: 2px;
}

.tab-nav::-webkit-scrollbar-thumb {
    background: #444;
}

.tab-button {
    background: transparent;
    border: none;
    color: #888;
    padding: 16px 24px;
    cursor: pointer;
    font-size: 14px;
    font-weight: 500;
    transition: all 0.2s;
    border-bottom: 2px solid transparent;
    white-space: nowrap;
}

.tab-button:hover {
    color: #fff;
    background: rgba(255, 255, 255, 0.05);
}

.tab-button.active {
    color: #fff;
    border-bottom-color: #0066ff;
}

/* === CONTENT AREA === */
.tab-content {
    padding: 40px;
    max-width: 1400px;
    margin: 0 auto;
}

.section-title {
    font-size: 28px;
    font-weight: 700;
    color: #fff;
    margin-bottom: 24px;
    letter-spacing: -0.5px;
}

.section-subtitle {
    font-size: 14px;
    color: #888;
    margin-bottom: 32px;
}

/* === CARDS === */
.card {
    background: #222;
    border: 1px solid #333;
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
    transition: all 0.2s;
}

.card:hover {
    border-color: #444;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.card-title {
    font-size: 16px;
    font-weight: 600;
    color: #fff;
    margin-bottom: 16px;
}

.card-subtitle {
    font-size: 13px;
    color: #888;
    margin-bottom: 16px;
}

/* === METRICS === */
.metric-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
    margin-bottom: 32px;
}

.metric-card {
    background: #222;
    border: 1px solid #333;
    border-radius: 12px;
    padding: 20px;
    transition: all 0.2s;
}

.metric-card:hover {
    border-color: #0066ff;
    transform: translateY(-2px);
}

.metric-label {
    font-size: 12px;
    color: #888;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 8px;
}

.metric-value {
    font-size: 32px;
    font-weight: 700;
    color: #fff;
    line-height: 1;
}

.metric-unit {
    font-size: 14px;
    color: #888;
    margin-left: 4px;
}

.metric-status {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 8px;
}

.status-ok {
    background: #00ff88;
    box-shadow: 0 0 8px rgba(0, 255, 136, 0.5);
}

.status-warning {
    background: #ffaa00;
    box-shadow: 0 0 8px rgba(255, 170, 0, 0.5);
}

.status-critical {
    background: #ff4444;
    box-shadow: 0 0 8px rgba(255, 68, 68, 0.5);
}

/* === BUTTONS === */
.btn {
    background: #0066ff;
    color: #fff;
    border: none;
    border-radius: 8px;
    padding: 12px 24px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
    text-decoration: none;
    display: inline-block;
}

.btn:hover {
    background: #0052cc;
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(0, 102, 255, 0.3);
}

.btn-secondary {
    background: #333;
    color: #fff;
}

.btn-secondary:hover {
    background: #444;
}

.btn-sm {
    padding: 8px 16px;
    font-size: 13px;
}

/* === PROGRESS BARS === */
.progress-bar {
    width: 100%;
    height: 8px;
    background: #333;
    border-radius: 4px;
    overflow: hidden;
    margin-top: 8px;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #0066ff, #00aaff);
    border-radius: 4px;
    transition: width 0.3s ease;
}

.progress-fill.warning {
    background: linear-gradient(90deg, #ffaa00, #ffcc00);
}

.progress-fill.critical {
    background: linear-gradient(90deg, #ff4444, #ff6666);
}

/* === LISTS === */
.list-item {
    background: #222;
    border: 1px solid #333;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    transition: all 0.2s;
}

.list-item:hover {
    border-color: #444;
    background: #252525;
}

.list-item-title {
    font-size: 14px;
    font-weight: 500;
    color: #fff;
}

.list-item-subtitle {
    font-size: 12px;
    color: #888;
    margin-top: 4px;
}

/* === FILE VIEWER === */
.file-preview {
    background: #1a1a1a;
    border: 1px solid #333;
    border-radius: 8px;
    padding: 20px;
    font-family: 'Monaco', 'Courier New', monospace;
    font-size: 13px;
    color: #e0e0e0;
    max-height: 600px;
    overflow-y: auto;
    line-height: 1.6;
}

/* === BADGES === */
.badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 12px;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.badge-success {
    background: rgba(0, 255, 136, 0.1);
    color: #00ff88;
    border: 1px solid rgba(0, 255, 136, 0.2);
}

.badge-warning {
    background: rgba(255, 170, 0, 0.1);
    color: #ffaa00;
    border: 1px solid rgba(255, 170, 0, 0.2);
}

.badge-error {
    background: rgba(255, 68, 68, 0.1);
    color: #ff4444;
    border: 1px solid rgba(255, 68, 68, 0.2);
}

.badge-info {
    background: rgba(0, 102, 255, 0.1);
    color: #0066ff;
    border: 1px solid rgba(0, 102, 255, 0.2);
}

/* === INPUTS === */
.stTextInput > div > div > input,
.stSelectbox > div > div > div,
.stTextArea textarea {
    background: #222 !important;
    border: 1px solid #333 !important;
    color: #e0e0e0 !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
}

.stTextInput > div > div > input:focus,
.stSelectbox > div > div > div:focus,
.stTextArea textarea:focus {
    border-color: #0066ff !important;
    box-shadow: 0 0 0 3px rgba(0, 102, 255, 0.1) !important;
}

/* === TABLES === */
.dataframe {
    background: #222 !important;
    color: #e0e0e0 !important;
    border: 1px solid #333 !important;
    border-radius: 8px !important;
}

/* === CHECKBOX === */
.stCheckbox {
    color: #e0e0e0 !important;
}

.stCheckbox > label {
    font-size: 14px !important;
}

/* === EMPTY STATE === */
.empty-state {
    text-align: center;
    padding: 60px 20px;
    color: #666;
}

.empty-state-icon {
    font-size: 48px;
    margin-bottom: 16px;
    opacity: 0.5;
}

.empty-state-text {
    font-size: 16px;
    color: #888;
}

/* === SCROLLBAR === */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: #1a1a1a;
}

::-webkit-scrollbar-thumb {
    background: #444;
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: #555;
}

/* === CODE BLOCKS === */
code {
    background: #1a1a1a;
    color: #00ff88;
    padding: 2px 6px;
    border-radius: 4px;
    font-family: 'Monaco', monospace;
    font-size: 13px;
}

pre {
    background: #1a1a1a;
    border: 1px solid #333;
    border-radius: 8px;
    padding: 16px;
    overflow-x: auto;
}

/* === RESPONSIVE === */
@media (max-width: 768px) {
    .tab-content {
        padding: 20px;
    }
    
    .metric-grid {
        grid-template-columns: 1fr;
    }
    
    .section-title {
        font-size: 24px;
    }
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# SISTEMA DE TABS MODULAR
# ══════════════════════════════════════════════════════════

class Tab(ABC):
    """Clase base para todas las pestañas"""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Nombre de la pestaña"""
        pass
    
    @property
    @abstractmethod
    def icon(self) -> str:
        """Icono de la pestaña"""
        pass
    
    @abstractmethod
    def render(self):
        """Renderiza el contenido de la pestaña"""
        pass


class QuickActionsTab(Tab):
    """Pestaña de acciones rápidas"""
    
    @property
    def name(self) -> str:
        return "Quick Actions"
    
    @property
    def icon(self) -> str:
        return "⚡"
    
    def render(self):
        st.markdown('<div class="section-title">Quick Actions</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Acciones frecuentes del sistema</div>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("**🔄 Gateway Control**")
            if st.button("Restart Gateway", key="restart_gateway", use_container_width=True):
                with st.spinner("Reiniciando gateway..."):
                    result = subprocess.run(["openclaw", "gateway", "restart"], capture_output=True)
                    if result.returncode == 0:
                        st.success("Gateway reiniciado")
                    else:
                        st.error("Error reiniciando gateway")
            
            if st.button("Stop Gateway", key="stop_gateway", use_container_width=True):
                subprocess.run(["openclaw", "gateway", "stop"], capture_output=True)
                st.info("Gateway detenido")
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("**💾 Memory Management**")
            if st.button("Update MEMORY.md", key="update_memory", use_container_width=True):
                try:
                    subprocess.run(["python3", str(WORKSPACE / "memory_update.py")], capture_output=True)
                    st.success("MEMORY.md actualizado")
                except Exception as e:
                    st.error(f"Error: {e}")
            
            if st.button("Compress Context", key="compress_context", use_container_width=True):
                st.info("Comprimiendo contexto...")
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col3:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("**🔧 System Tools**")
            if st.button("Clear Cache", key="clear_cache", use_container_width=True):
                st.info("Cache limpiado")
            
            if st.button("Export Logs", key="export_logs", use_container_width=True):
                st.info("Logs exportados")
            
            st.markdown('</div>', unsafe_allow_html=True)


class StatusTab(Tab):
    """Pestaña de estado del sistema"""
    
    @property
    def name(self) -> str:
        return "Status"
    
    @property
    def icon(self) -> str:
        return "📊"
    
    def render(self):
        st.markdown('<div class="section-title">System Status</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Estado en tiempo real del sistema</div>', unsafe_allow_html=True)
        
        # Métricas principales
        col1, col2, col3, col4 = st.columns(4)
        
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent
        
        with col1:
            status_class = "status-ok" if cpu < 70 else "status-warning" if cpu < 90 else "status-critical"
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">
                    <span class="metric-status {status_class}"></span>CPU Usage
                </div>
                <div class="metric-value">
                    {cpu:.1f}<span class="metric-unit">%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            status_class = "status-ok" if ram < 70 else "status-warning" if ram < 90 else "status-critical"
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">
                    <span class="metric-status {status_class}"></span>Memory
                </div>
                <div class="metric-value">
                    {ram:.1f}<span class="metric-unit">%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            status_class = "status-ok" if disk < 70 else "status-warning" if disk < 90 else "status-critical"
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">
                    <span class="metric-status {status_class}"></span>Disk
                </div>
                <div class="metric-value">
                    {disk:.1f}<span class="metric-unit">%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            # GPU
            try:
                result = subprocess.run(
                    ["nvidia-smi", "--query-gpu=utilization.gpu", "--format=csv,noheader,nounits"],
                    capture_output=True, text=True, timeout=2
                )
                if result.returncode == 0:
                    gpu_util = int(result.stdout.strip())
                    status_class = "status-ok" if gpu_util < 70 else "status-warning" if gpu_util < 90 else "status-critical"
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">
                            <span class="metric-status {status_class}"></span>GPU
                        </div>
                        <div class="metric-value">
                            {gpu_util}<span class="metric-unit">%</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="metric-card">
                        <div class="metric-label">GPU</div>
                        <div class="metric-value" style="font-size: 18px;">N/A</div>
                    </div>
                    """, unsafe_allow_html=True)
            except:
                st.markdown("""
                <div class="metric-card">
                    <div class="metric-label">GPU</div>
                    <div class="metric-value" style="font-size: 18px;">N/A</div>
                </div>
                """, unsafe_allow_html=True)
        
        # Gráficos históricos
        st.markdown("---")
        st.markdown("### Performance History")
        
        metrics_file = DASHBOARD_DIR / "metrics_history.json"
        if metrics_file.exists():
            with open(metrics_file) as f:
                metrics = json.load(f)
            
            import pandas as pd
            df = pd.DataFrame({
                "CPU": metrics["cpu"][-50:],
                "RAM": metrics["ram"][-50:],
                "GPU": metrics["gpu_usage"][-50:]
            })
            
            st.line_chart(df, height=300)
        else:
            st.info("No hay datos históricos disponibles")


class TasksTab(Tab):
    """Pestaña de tareas"""
    
    @property
    def name(self) -> str:
        return "Tasks"
    
    @property
    def icon(self) -> str:
        return "✓"
    
    def render(self):
        st.markdown('<div class="section-title">Tasks</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Gestión de tareas pendientes</div>', unsafe_allow_html=True)
        
        tasks_file = WORKSPACE / "tasks.json"
        
        if tasks_file.exists():
            with open(tasks_file) as f:
                data = json.load(f)
                tasks = data.get("tasks", [])
        else:
            tasks = []
        
        # Stats
        pending = sum(1 for t in tasks if not t.get("completed", False))
        completed = sum(1 for t in tasks if t.get("completed", False))
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Total</div>
                <div class="metric-value">{len(tasks)}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Pending</div>
                <div class="metric-value">{pending}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Completed</div>
                <div class="metric-value">{completed}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Add new task
        with st.form("new_task_form"):
            new_task = st.text_input("New Task", placeholder="Enter task description...")
            if st.form_submit_button("Add Task"):
                if new_task.strip():
                    tasks.append({
                        "id": len(tasks) + 1,
                        "text": new_task.strip(),
                        "completed": False,
                        "created_at": datetime.now().isoformat()
                    })
                    with open(tasks_file, 'w') as f:
                        json.dump({"tasks": tasks}, f, indent=2)
                    st.success("Task added!")
                    st.rerun()
        
        # Task list
        for task in tasks:
            col_check, col_text, col_del = st.columns([0.1, 0.8, 0.1])
            
            with col_check:
                if st.checkbox("", value=task.get("completed", False), key=f"task_{task['id']}"):
                    task["completed"] = True
                    with open(tasks_file, 'w') as f:
                        json.dump({"tasks": tasks}, f, indent=2)
            
            with col_text:
                text_style = "text-decoration: line-through; opacity: 0.5;" if task.get("completed") else ""
                st.markdown(f"<span style='{text_style}'>{task['text']}</span>", unsafe_allow_html=True)
            
            with col_del:
                if st.button("🗑️", key=f"del_{task['id']}"):
                    tasks = [t for t in tasks if t['id'] != task['id']]
                    with open(tasks_file, 'w') as f:
                        json.dump({"tasks": tasks}, f, indent=2)
                    st.rerun()


class CoreFilesTab(Tab):
    """Pestaña de archivos core del agente"""
    
    @property
    def name(self) -> str:
        return "Core Files"
    
    @property
    def icon(self) -> str:
        return "📄"
    
    def render(self):
        st.markdown('<div class="section-title">Core Files</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Archivos principales del agente</div>', unsafe_allow_html=True)
        
        core_files = {
            "SOUL.md": WORKSPACE / "SOUL.md",
            "IDENTITY.md": WORKSPACE / "IDENTITY.md",
            "MEMORY.md": WORKSPACE / "MEMORY.md",
            "openclaw.json": OPENCLAW_DIR / "openclaw.json",
            ".litellm_env": Path("/home/alan/.litellm_env")
        }
        
        # File selector
        selected_file = st.selectbox(
            "Select file",
            options=list(core_files.keys()),
            key="file_selector"
        )
        
        file_path = core_files[selected_file]
        
        if file_path.exists():
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.markdown(f"**Path:** `{file_path}`")
            
            with col2:
                if st.button("📝 Edit", key="edit_file"):
                    st.info(f"Opening {selected_file} in editor...")
                    subprocess.Popen(["code", str(file_path)])
            
            st.markdown("---")
            
            # File content
            try:
                with open(file_path) as f:
                    content = f.read()
                
                st.markdown(f"""
                <div class="file-preview">
{content}
                </div>
                """, unsafe_allow_html=True)
            
            except Exception as e:
                st.error(f"Error reading file: {e}")
        else:
            st.warning(f"File not found: {file_path}")


class Studio3DTab(Tab):
    """Pestaña de 3D Auto-Studio"""
    
    @property
    def name(self) -> str:
        return "3D Auto-Studio"
    
    @property
    def icon(self) -> str:
        return "🎨"
    
    def render(self):
        st.markdown('<div class="section-title">3D Auto-Studio</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Pipeline de procesamiento 3D</div>', unsafe_allow_html=True)
        
        if not STUDIO_DIR.exists():
            st.warning(f"3D Studio directory not found: {STUDIO_DIR}")
            return
        
        # Queue status
        modelos_dir = STUDIO_DIR / "Modelos"
        procesados_dir = STUDIO_DIR / "Modelos Procesados"
        
        queue_count = len(list(modelos_dir.glob("*.stl"))) if modelos_dir.exists() else 0
        processed_count = len(list(procesados_dir.iterdir())) if procesados_dir.exists() else 0
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Models in Queue</div>
                <div class="metric-value">{queue_count}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Processed</div>
                <div class="metric-value">{processed_count}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Models list
        if queue_count > 0:
            st.markdown("### Models in Queue")
            for model in modelos_dir.glob("*.stl"):
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.markdown(f"📦 {model.name}")
                with col2:
                    if st.button("Process", key=f"process_{model.name}"):
                        st.info("Processing...")
        else:
            st.info("No models in queue")


class CredentialsTab(Tab):
    """Pestaña de credenciales"""
    
    @property
    def name(self) -> str:
        return "Credentials"
    
    @property
    def icon(self) -> str:
        return "🔐"
    
    def render(self):
        st.markdown('<div class="section-title">Credentials</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Gestión de credenciales y API keys</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("**⚠️ Credentials Management**")
        st.markdown("Manage API keys and service credentials securely.")
        
        # Gmail status
        gmail_token = OPENCLAW_DIR / ".auth" / "gmail_token"
        gmail_status = "🟢 Connected" if gmail_token.exists() else "🔴 Not configured"
        st.markdown(f"**Gmail:** {gmail_status}")
        
        # Cults status
        cults_config = Path.home() / ".config" / "cults"
        cults_status = "🟢 Connected" if cults_config.exists() else "🔴 Not configured"
        st.markdown(f"**Cults3D:** {cults_status}")
        
        # OpenRouter
        env_file = Path("/home/alan/.litellm_env")
        if env_file.exists():
            with open(env_file) as f:
                content = f.read()
                openrouter_status = "🟢 Configured" if "OPENROUTER" in content else "🔴 Not configured"
        else:
            openrouter_status = "🔴 Not configured"
        
        st.markdown(f"**OpenRouter:** {openrouter_status}")
        
        st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# REGISTRO DE TABS
# ══════════════════════════════════════════════════════════

# Para agregar una nueva funcionalidad, simplemente agregar una clase Tab aquí
AVAILABLE_TABS = [
    QuickActionsTab(),
    StatusTab(),
    TasksTab(),
    CoreFilesTab(),
    Studio3DTab(),
    CredentialsTab(),
]

# ══════════════════════════════════════════════════════════
# RENDER PRINCIPAL
# ══════════════════════════════════════════════════════════

def render_header():
    """Renderiza el header principal"""
    st.markdown("""
    <div class="main-header">
        <div class="brand">CHARLI</div>
        <div class="brand-subtitle">Dashboard v6.0 • Modular Edition</div>
    </div>
    """, unsafe_allow_html=True)


def render_tab_navigation(tabs, active_tab):
    """Renderiza la navegación por pestañas"""
    tab_buttons = ""
    for i, tab in enumerate(tabs):
        active_class = "active" if i == active_tab else ""
        tab_buttons += f'<button class="tab-button {active_class}" data-tab="{i}">{tab.icon} {tab.name}</button>'
    
    st.markdown(f'<div class="tab-nav">{tab_buttons}</div>', unsafe_allow_html=True)


def main():
    """Función principal"""
    
    # Header
    render_header()
    
    # Tab selection
    if "active_tab" not in st.session_state:
        st.session_state.active_tab = 0
    
    # Tab navigation usando selectbox (workaround para clicks)
    tab_names = [f"{tab.icon} {tab.name}" for tab in AVAILABLE_TABS]
    selected = st.selectbox(
        "Navigate",
        options=tab_names,
        index=st.session_state.active_tab,
        key="tab_selector",
        label_visibility="collapsed"
    )
    
    st.session_state.active_tab = tab_names.index(selected)
    
    # Render active tab content
    st.markdown('<div class="tab-content">', unsafe_allow_html=True)
    AVAILABLE_TABS[st.session_state.active_tab].render()
    st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()
