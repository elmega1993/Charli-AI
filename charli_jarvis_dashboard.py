"""
🖥️ CHARLI DASHBOARD v5.0 - JARVIS EDITION
==========================================
Dashboard futurista estilo JARVIS de Iron Man
"""

import streamlit as st
import psutil
import os
import subprocess
import time
import requests
import json
from datetime import datetime
import logging
from functools import wraps
import pandas as pd

# ══════════════════════════════════════════════════════════
# CONFIGURACIÓN DE PÁGINA
# ══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="CHARLI SYSTEM",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ══════════════════════════════════════════════════════════
# LOGGING CONFIGURATION
# ══════════════════════════════════════════════════════════
LOG_DIR = "/home/alan/.openclaw/logs"
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.FileHandler(f'{LOG_DIR}/dashboard.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("CharliDashboard")

# Decorator para manejar errores
def safe_system_call(default_return=None):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except subprocess.TimeoutExpired:
                logger.warning(f"{func.__name__}: Timeout")
                return default_return
            except FileNotFoundError as e:
                logger.error(f"{func.__name__}: {e}")
                return default_return
            except Exception as e:
                logger.error(f"{func.__name__}: {e}", exc_info=True)
                return default_return
        return wrapper
    return decorator

# ══════════════════════════════════════════════════════════
# PATHS Y CONFIGURACIÓN
# ══════════════════════════════════════════════════════════
WORKSPACE = "/home/alan/.openclaw/workspace"
ENV_FILE = "/home/alan/.litellm_env"
LOG_FILE = "/home/alan/.openclaw/logs/latest.log"
STUDIO_DIR = "/home/alan/Documentos/3D Auto-Studio"
METRICS_FILE = "/home/alan/Documentos/Dashboard-Charli/metrics_history.json"
TASKS_FILE = "/home/alan/.openclaw/workspace/tasks.json"

# ══════════════════════════════════════════════════════════
# CSS FUTURISTA TIPO JARVIS
# ══════════════════════════════════════════════════════════

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap" rel="stylesheet">

<style>
/* === RESET Y BASE === */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Rajdhani', sans-serif !important;
    background: #000510 !important;
    color: #00ffff !important;
}

/* === OCULTAR ELEMENTOS STREAMLIT === */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* === BACKGROUND ANIMADO === */
.stApp {
    background: 
        radial-gradient(circle at 20% 50%, rgba(0, 100, 255, 0.15) 0%, transparent 50%),
        radial-gradient(circle at 80% 20%, rgba(0, 255, 255, 0.1) 0%, transparent 50%),
        radial-gradient(circle at 40% 90%, rgba(100, 0, 255, 0.1) 0%, transparent 50%),
        linear-gradient(180deg, #000510 0%, #001020 100%);
    background-attachment: fixed;
    animation: bgShift 15s ease infinite;
}

@keyframes bgShift {
    0%, 100% { background-position: 0% 0%; }
    50% { background-position: 100% 100%; }
}

/* === GRID LINES === */
.stApp::before {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-image: 
        linear-gradient(rgba(0, 255, 255, 0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 255, 255, 0.03) 1px, transparent 1px);
    background-size: 50px 50px;
    pointer-events: none;
    z-index: 0;
}

/* === TIPOGRAFÍA === */
h1, h2, h3, h4, h5, h6 {
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 700 !important;
    color: #00ffff !important;
    text-shadow: 0 0 10px rgba(0, 255, 255, 0.5);
}

/* === GAUGE CIRCULAR === */
.circular-gauge {
    position: relative;
    width: 140px;
    height: 140px;
    margin: 15px auto;
}

.circular-gauge svg {
    transform: rotate(-90deg);
    filter: drop-shadow(0 0 10px rgba(0, 255, 255, 0.6));
}

.circular-gauge circle {
    fill: none;
    stroke-width: 10;
    stroke-linecap: round;
}

.circular-gauge .bg-circle {
    stroke: rgba(0, 255, 255, 0.1);
}

.circular-gauge .progress-circle {
    stroke-dasharray: 377;
    stroke-dashoffset: 377;
    transition: stroke-dashoffset 1s cubic-bezier(0.4, 0, 0.2, 1);
}

.gauge-center {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    text-align: center;
}

.gauge-value {
    font-family: 'Orbitron', sans-serif;
    font-size: 2em;
    font-weight: 900;
    color: #00ffff;
    text-shadow: 0 0 15px rgba(0, 255, 255, 0.8);
    display: block;
}

.gauge-label {
    font-size: 0.7em;
    color: rgba(0, 255, 255, 0.7);
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-top: 5px;
    display: block;
}

.gauge-sublabel {
    font-size: 0.6em;
    color: rgba(0, 255, 255, 0.5);
    margin-top: 2px;
}

/* === TARJETAS CON GLOW === */
.glow-card {
    background: rgba(0, 20, 40, 0.4);
    border: 1px solid rgba(0, 255, 255, 0.3);
    border-radius: 12px;
    padding: 20px;
    margin: 10px 0;
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
}

.glow-card:hover {
    border-color: rgba(0, 255, 255, 0.8);
    box-shadow: 
        0 0 20px rgba(0, 255, 255, 0.3),
        inset 0 0 20px rgba(0, 255, 255, 0.05);
    transform: translateY(-2px);
}

.glow-card::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: linear-gradient(
        45deg,
        transparent,
        rgba(0, 255, 255, 0.05),
        transparent
    );
    transform: rotate(45deg);
    animation: shimmer 3s infinite;
}

@keyframes shimmer {
    0% { transform: translateX(-100%) rotate(45deg); }
    100% { transform: translateX(100%) rotate(45deg); }
}

/* === STATUS DOTS === */
.status-indicator {
    display: inline-block;
    width: 12px;
    height: 12px;
    border-radius: 50%;
    margin-right: 8px;
    animation: pulse 2s ease-in-out infinite;
}

.status-online {
    background: #00ff00;
    box-shadow: 0 0 10px #00ff00, 0 0 20px #00ff00;
}

.status-warning {
    background: #ffaa00;
    box-shadow: 0 0 10px #ffaa00, 0 0 20px #ffaa00;
}

.status-critical {
    background: #ff0000;
    box-shadow: 0 0 10px #ff0000, 0 0 20px #ff0000;
}

.status-offline {
    background: #666;
    box-shadow: 0 0 5px #666;
}

@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.7; transform: scale(0.95); }
}

/* === HEADER HOLOGRÁFICO === */
.holo-header {
    font-family: 'Orbitron', sans-serif;
    font-size: 3em;
    font-weight: 900;
    text-align: center;
    color: #00ffff;
    text-shadow: 
        0 0 5px rgba(0, 255, 255, 0.8),
        0 0 10px rgba(0, 255, 255, 0.6),
        0 0 20px rgba(0, 255, 255, 0.4),
        0 0 40px rgba(0, 255, 255, 0.2);
    letter-spacing: 8px;
    margin: 20px 0;
    animation: flicker 3s infinite;
}

@keyframes flicker {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.98; }
    75% { opacity: 0.99; }
}

.holo-subheader {
    font-size: 0.35em;
    display: block;
    margin-top: 10px;
    opacity: 0.7;
    letter-spacing: 4px;
}

/* === DATA STREAM === */
.data-stream {
    font-family: 'Courier New', monospace;
    color: rgba(0, 255, 0, 0.6);
    font-size: 0.75em;
    text-align: center;
    overflow: hidden;
    white-space: nowrap;
    margin: 10px 0;
}

.data-stream-text {
    display: inline-block;
    animation: scroll 30s linear infinite;
}

@keyframes scroll {
    0% { transform: translateX(100%); }
    100% { transform: translateX(-100%); }
}

/* === SECTION HEADERS === */
.section-header {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.5em;
    color: #00ffff;
    text-transform: uppercase;
    letter-spacing: 4px;
    padding: 10px 0;
    border-bottom: 2px solid rgba(0, 255, 255, 0.3);
    margin: 20px 0;
    position: relative;
}

.section-header::before {
    content: '▶';
    margin-right: 10px;
    color: #00ffff;
    animation: blink 1s infinite;
}

@keyframes blink {
    0%, 50%, 100% { opacity: 1; }
    25%, 75% { opacity: 0; }
}

/* === MÉTRICAS COMPACTAS === */
.compact-metric {
    background: rgba(0, 20, 40, 0.6);
    border-left: 3px solid #00ffff;
    padding: 10px 15px;
    margin: 5px 0;
    border-radius: 4px;
    transition: all 0.3s ease;
}

.compact-metric:hover {
    background: rgba(0, 40, 80, 0.6);
    border-left-color: #00ff00;
    transform: translateX(5px);
}

.metric-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 5px 0;
}

.metric-label-compact {
    font-size: 0.85em;
    color: rgba(0, 255, 255, 0.7);
    text-transform: uppercase;
}

.metric-value-compact {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.1em;
    color: #00ffff;
    font-weight: 700;
}

/* === PROGRESS BAR FUTURISTA === */
.futuristic-progress {
    width: 100%;
    height: 8px;
    background: rgba(0, 255, 255, 0.1);
    border-radius: 4px;
    overflow: hidden;
    position: relative;
    margin: 5px 0;
}

.futuristic-progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #00ffff, #0080ff);
    border-radius: 4px;
    box-shadow: 0 0 10px rgba(0, 255, 255, 0.6);
    transition: width 0.5s ease;
    position: relative;
    overflow: hidden;
}

.futuristic-progress-fill::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
    animation: progressShine 2s infinite;
}

@keyframes progressShine {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}

/* === BOTONES FUTURISTAS === */
.stButton > button {
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, rgba(0, 100, 200, 0.3), rgba(0, 150, 255, 0.3)) !important;
    border: 2px solid rgba(0, 255, 255, 0.5) !important;
    color: #00ffff !important;
    border-radius: 8px !important;
    padding: 10px 20px !important;
    text-transform: uppercase !important;
    letter-spacing: 2px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 0 15px rgba(0, 255, 255, 0.2) !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, rgba(0, 150, 255, 0.5), rgba(0, 200, 255, 0.5)) !important;
    border-color: #00ffff !important;
    box-shadow: 0 0 25px rgba(0, 255, 255, 0.5) !important;
    transform: translateY(-2px) !important;
}

/* === INPUTS === */
.stTextInput > div > div > input,
.stSelectbox > div > div > div {
    background: rgba(0, 20, 40, 0.6) !important;
    border: 1px solid rgba(0, 255, 255, 0.3) !important;
    color: #00ffff !important;
    border-radius: 6px !important;
}

.stTextInput > div > div > input:focus,
.stSelectbox > div > div > div:focus {
    border-color: #00ffff !important;
    box-shadow: 0 0 15px rgba(0, 255, 255, 0.3) !important;
}

/* === CHECKBOX === */
.stCheckbox {
    color: #00ffff !important;
}

/* === EXPANDER === */
.streamlit-expanderHeader {
    background: rgba(0, 20, 40, 0.6) !important;
    border: 1px solid rgba(0, 255, 255, 0.3) !important;
    border-radius: 8px !important;
    color: #00ffff !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 700 !important;
}

.streamlit-expanderHeader:hover {
    border-color: rgba(0, 255, 255, 0.6) !important;
    box-shadow: 0 0 15px rgba(0, 255, 255, 0.2) !important;
}

/* === SCROLLBAR === */
::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

::-webkit-scrollbar-track {
    background: rgba(0, 20, 40, 0.3);
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #00ffff, #0080ff);
    border-radius: 5px;
    box-shadow: 0 0 10px rgba(0, 255, 255, 0.5);
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(180deg, #00ff00, #00ffff);
}

/* === CHAT MESSAGES === */
.stChatMessage {
    background: rgba(0, 20, 40, 0.4) !important;
    border-left: 3px solid #00ffff !important;
    border-radius: 8px !important;
    margin: 10px 0 !important;
}

/* === TABS === */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: rgba(0, 20, 40, 0.4);
    border: 1px solid rgba(0, 255, 255, 0.3);
    border-radius: 8px 8px 0 0;
    color: rgba(0, 255, 255, 0.7);
    font-family: 'Rajdhani', sans-serif;
    font-weight: 700;
}

.stTabs [aria-selected="true"] {
    background: rgba(0, 100, 200, 0.3);
    border-color: #00ffff;
    color: #00ffff;
    box-shadow: 0 0 15px rgba(0, 255, 255, 0.3);
}

/* === ALERTS === */
.custom-alert {
    padding: 15px 20px;
    border-radius: 8px;
    margin: 10px 0;
    border-left: 4px solid;
    font-family: 'Rajdhani', sans-serif;
    font-weight: 500;
}

.alert-info {
    background: rgba(0, 100, 255, 0.2);
    border-left-color: #0080ff;
    color: #00b0ff;
}

.alert-success {
    background: rgba(0, 255, 100, 0.2);
    border-left-color: #00ff00;
    color: #00ff88;
}

.alert-warning {
    background: rgba(255, 170, 0, 0.2);
    border-left-color: #ffaa00;
    color: #ffcc00;
}

.alert-critical {
    background: rgba(255, 0, 0, 0.2);
    border-left-color: #ff0000;
    color: #ff4444;
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# FUNCIONES UTILITARIAS
# ══════════════════════════════════════════════════════════

def get_system_stats():
    return {
        "cpu": psutil.cpu_percent(interval=0.5),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent
    }

@safe_system_call(default_return=None)
def get_gpu_stats():
    """Obtiene estadísticas de la GPU NVIDIA"""
    result = subprocess.run(
        ["nvidia-smi", "--query-gpu=name,memory.used,memory.total,utilization.gpu,temperature.gpu", 
         "--format=csv,noheader,nounits"],
        capture_output=True, text=True, timeout=5
    )
    if result.returncode == 0:
        parts = result.stdout.strip().split(",")
        if len(parts) >= 5:
            return {
                "name": parts[0].strip(),
                "memory_used": int(parts[1]),
                "memory_total": int(parts[2]),
                "util": int(parts[3]),
                "temp": int(parts[4])
            }
    return None

@safe_system_call(default_return=None)
def get_cpu_temperature():
    """Obtiene temperatura del CPU"""
    result = subprocess.run(
        ["cat", "/sys/class/thermal/thermal_zone0/temp"],
        capture_output=True, text=True, timeout=2
    )
    if result.returncode == 0:
        return float(result.stdout.strip()) / 1000
    return None

def get_openclaw_context():
    """Obtiene el contexto real de OpenClaw"""
    sessions_dir = "/home/alan/.openclaw/agents/main/sessions"
    if not os.path.exists(sessions_dir):
        return None, None
    
    latest_file = None
    latest_time = 0
    
    for f in os.listdir(sessions_dir):
        if f.endswith('.jsonl'):
            path = os.path.join(sessions_dir, f)
            mtime = os.path.getmtime(path)
            if mtime > latest_time:
                latest_time = mtime
                latest_file = path
    
    if not latest_file:
        return None, None
    
    size_bytes = os.path.getsize(latest_file)
    tokens = int(size_bytes / 4)
    return tokens, latest_file

# ══════════════════════════════════════════════════════════
# COMPONENTES VISUALES
# ══════════════════════════════════════════════════════════

def circular_gauge(value, max_value, label, sublabel=""):
    """Crea un gauge circular tipo JARVIS"""
    percentage = min((value / max_value) * 100, 100)
    circumference = 377  # 2 * π * 60
    offset = circumference - (percentage / 100 * circumference)
    
    # Color basado en porcentaje
    if percentage < 50:
        stroke_color = "#00ff00"
        glow_color = "0, 255, 0"
    elif percentage < 75:
        stroke_color = "#ffaa00"
        glow_color = "255, 170, 0"
    else:
        stroke_color = "#ff0000"
        glow_color = "255, 0, 0"
    
    return f"""
    <div class="circular-gauge">
        <svg width="140" height="140">
            <circle class="bg-circle" cx="70" cy="70" r="60"></circle>
            <circle class="progress-circle" cx="70" cy="70" r="60"
                    style="stroke: {stroke_color}; stroke-dashoffset: {offset};
                           filter: drop-shadow(0 0 8px rgba({glow_color}, 0.8));"></circle>
        </svg>
        <div class="gauge-center">
            <span class="gauge-value">{percentage:.0f}%</span>
            <span class="gauge-label">{label}</span>
            {f'<span class="gauge-sublabel">{sublabel}</span>' if sublabel else ''}
        </div>
    </div>
    """

def status_indicator(status):
    """Retorna el HTML para un indicador de estado"""
    status_classes = {
        "online": "status-online",
        "warning": "status-warning",
        "critical": "status-critical",
        "offline": "status-offline"
    }
    return f'<span class="status-indicator {status_classes.get(status, "status-offline")}"></span>'

# ══════════════════════════════════════════════════════════
# MÉTRICAS COLLECTOR (Background)
# ══════════════════════════════════════════════════════════
import threading
from pathlib import Path
from collections import deque

class MetricsStorage:
    def __init__(self, filepath, max_hours=168):
        self.filepath = Path(filepath)
        self.max_entries = max_hours
        self._cache = None
        self._last_load = 0
    
    def load(self, force=False):
        now = time.time()
        if not force and self._cache and (now - self._last_load) < 10:
            return self._cache
        
        if not self.filepath.exists():
            self._cache = {
                "timestamps": deque(maxlen=self.max_entries),
                "cpu": deque(maxlen=self.max_entries),
                "ram": deque(maxlen=self.max_entries),
                "disk": deque(maxlen=self.max_entries),
                "gpu_usage": deque(maxlen=self.max_entries),
                "gpu_temp": deque(maxlen=self.max_entries),
                "cpu_temp": deque(maxlen=self.max_entries),
                "context_tokens": deque(maxlen=self.max_entries)
            }
        else:
            try:
                with open(self.filepath) as f:
                    data = json.load(f)
                self._cache = {k: deque(v, maxlen=self.max_entries) for k, v in data.items()}
            except Exception as e:
                logger.error(f"Error cargando métricas: {e}")
                self._cache = {}
        
        self._last_load = now
        return self._cache
    
    def append(self, new_metrics):
        data = self.load()
        for key, value in new_metrics.items():
            if key in data:
                data[key].append(value)
        self._save(data)
    
    def _save(self, data):
        try:
            self.filepath.parent.mkdir(parents=True, exist_ok=True)
            json_data = {k: list(v) for k, v in data.items()}
            with open(self.filepath, 'w') as f:
                json.dump(json_data, f, indent=2)
        except Exception as e:
            logger.error(f"Error guardando métricas: {e}")

metrics_storage = MetricsStorage(METRICS_FILE, max_hours=168)

def save_metrics():
    gpu_stats = get_gpu_stats()
    cpu_temp = get_cpu_temperature()
    context_tokens, _ = get_openclaw_context()
    
    new_data = {
        "timestamps": datetime.now().isoformat(),
        "cpu": psutil.cpu_percent(),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent,
        "gpu_usage": gpu_stats["util"] if gpu_stats else 0,
        "gpu_temp": gpu_stats["temp"] if gpu_stats else 0,
        "cpu_temp": cpu_temp if cpu_temp else 0,
        "context_tokens": context_tokens or 0
    }
    metrics_storage.append(new_data)

def load_metrics_history():
    data = metrics_storage.load()
    if data:
        return {k: list(v) for k, v in data.items()}
    return None

# Inicializar metrics collector en background
class MetricsCollector:
    def __init__(self, interval_seconds=60):
        self.interval = interval_seconds
        self.running = False
        self.thread = None
    
    def start(self):
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._collect_loop, daemon=True)
        self.thread.start()
    
    def _collect_loop(self):
        while self.running:
            try:
                save_metrics()
            except Exception as e:
                logger.error(f"Error guardando métricas: {e}")
            time.sleep(self.interval)

if 'metrics_collector' not in st.session_state:
    collector = MetricsCollector(interval_seconds=60)
    collector.start()
    st.session_state.metrics_collector = collector

# ══════════════════════════════════════════════════════════
# TASKS MANAGEMENT
# ══════════════════════════════════════════════════════════

def load_tasks():
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as f:
                return json.load(f).get("tasks", [])
        except:
            pass
    return []

def save_tasks(tasks):
    os.makedirs(os.path.dirname(TASKS_FILE), exist_ok=True)
    with open(TASKS_FILE, 'w') as f:
        json.dump({"tasks": tasks}, f, indent=2)

def add_task(task_text):
    tasks = load_tasks()
    tasks.append({
        "id": len(tasks) + 1,
        "text": task_text,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    save_tasks(tasks)
    return tasks

def toggle_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            break
    save_tasks(tasks)
    return tasks

def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)
    return tasks

# ══════════════════════════════════════════════════════════
# HEADER PRINCIPAL
# ══════════════════════════════════════════════════════════

# Determinar estado del sistema
gpu = get_gpu_stats()
cpu_temp = get_cpu_temperature()

if gpu and gpu['util'] < 50 and cpu_temp and cpu_temp < 60:
    system_status = "online"
elif gpu and gpu['util'] < 80:
    system_status = "warning"
else:
    system_status = "critical"

st.markdown(f"""
<div class="holo-header">
    {status_indicator(system_status)}
    CHARLI SYSTEM
    <span class="holo-subheader">QUANTUM CORE v5.0 // JARVIS INTERFACE</span>
</div>
""", unsafe_allow_html=True)

# Data stream
context_tokens, _ = get_openclaw_context()
st.markdown(f"""
<div class="data-stream">
    <div class="data-stream-text">
        [SYSTEM ACTIVE] GPU:{gpu['name'] if gpu else 'N/A'} // CPU:{cpu_temp:.1f}°C if cpu_temp else 'N/A'} // 
        CONTEXT:{context_tokens:,} TOK if context_tokens else '0'} // ROUTING:MINIMAX-M2.1 // STATUS:OPERATIONAL
    </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# MÉTRICAS PRINCIPALES - GAUGES CIRCULARES
# ══════════════════════════════════════════════════════════

st.markdown('<div class="section-header">SYSTEM METRICS</div>', unsafe_allow_html=True)

stats = get_system_stats()

col1, col2, col3, col4 = st.columns(4)

with col1:
    if gpu:
        st.markdown(circular_gauge(
            gpu['memory_used'],
            gpu['memory_total'],
            "GPU VRAM",
            f"{gpu['memory_used']}/{gpu['memory_total']} MB"
        ), unsafe_allow_html=True)
    else:
        st.markdown(circular_gauge(0, 100, "GPU", "N/A"), unsafe_allow_html=True)

with col2:
    if gpu:
        st.markdown(circular_gauge(
            gpu['util'],
            100,
            "GPU LOAD",
            f"{gpu['temp']}°C"
        ), unsafe_allow_html=True)
    else:
        st.markdown(circular_gauge(0, 100, "GPU LOAD", "N/A"), unsafe_allow_html=True)

with col3:
    st.markdown(circular_gauge(
        stats['cpu'],
        100,
        "CPU USAGE",
        f"{cpu_temp:.1f}°C" if cpu_temp else ""
    ), unsafe_allow_html=True)

with col4:
    st.markdown(circular_gauge(
        stats['ram'],
        100,
        "MEMORY",
        f"{psutil.virtual_memory().used / (1024**3):.1f}GB"
    ), unsafe_allow_html=True)

# Segunda fila de gauges
col5, col6, col7, col8 = st.columns(4)

with col5:
    st.markdown(circular_gauge(
        stats['disk'],
        100,
        "DISK",
        f"{psutil.disk_usage('/').used / (1024**3):.0f}GB"
    ), unsafe_allow_html=True)

with col6:
    if context_tokens:
        st.markdown(circular_gauge(
            context_tokens,
            200000,
            "CONTEXT",
            f"{context_tokens:,} tok"
        ), unsafe_allow_html=True)
    else:
        st.markdown(circular_gauge(0, 200000, "CONTEXT", "0 tok"), unsafe_allow_html=True)

with col7:
    # Network activity
    net = psutil.net_io_counters()
    network_mb = (net.bytes_sent + net.bytes_recv) / (1024**2)
    st.markdown(circular_gauge(
        min(network_mb % 1000, 999),
        1000,
        "NETWORK",
        f"{network_mb:.0f}MB"
    ), unsafe_allow_html=True)

with col8:
    # Uptime (ficticio basado en boot time)
    boot_time = psutil.boot_time()
    uptime_hours = (time.time() - boot_time) / 3600
    st.markdown(circular_gauge(
        min(uptime_hours % 24, 23),
        24,
        "UPTIME",
        f"{uptime_hours:.1f}h"
    ), unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# GRÁFICOS HISTÓRICOS CON PLOTLY
# ══════════════════════════════════════════════════════════

st.markdown('<div class="section-header">PERFORMANCE ANALYTICS</div>', unsafe_allow_html=True)

metrics_history = load_metrics_history()

if metrics_history and len(metrics_history.get("cpu", [])) > 1:
    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        
        # Selector de rango
        col_range1, col_range2 = st.columns([3, 1])
        with col_range1:
            hours_range = st.slider("Timespan (hours)", 1, 24, 6, key="hours_slider")
        with col_range2:
            if st.button("🔄 REFRESH", key="refresh_metrics"):
                st.rerun()
        
        # Preparar datos
        df = pd.DataFrame({
            "CPU": metrics_history["cpu"][-hours_range:],
            "RAM": metrics_history["ram"][-hours_range:],
            "GPU": metrics_history["gpu_usage"][-hours_range:],
            "Context": [t/1000 for t in metrics_history["context_tokens"][-hours_range:]]  # En miles
        })
        
        # Crear gráfico
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=("CPU Usage", "Memory", "GPU Load", "Context Tokens (K)"),
            specs=[[{"type": "scatter"}, {"type": "scatter"}],
                   [{"type": "scatter"}, {"type": "scatter"}]]
        )
        
        # CPU
        fig.add_trace(
            go.Scatter(
                y=df['CPU'],
                name='CPU',
                line=dict(color='#00ffff', width=2),
                fill='tozeroy',
                fillcolor='rgba(0, 255, 255, 0.1)'
            ),
            row=1, col=1
        )
        
        # RAM
        fig.add_trace(
            go.Scatter(
                y=df['RAM'],
                name='RAM',
                line=dict(color='#00ff00', width=2),
                fill='tozeroy',
                fillcolor='rgba(0, 255, 0, 0.1)'
            ),
            row=1, col=2
        )
        
        # GPU
        fig.add_trace(
            go.Scatter(
                y=df['GPU'],
                name='GPU',
                line=dict(color='#ff00ff', width=2),
                fill='tozeroy',
                fillcolor='rgba(255, 0, 255, 0.1)'
            ),
            row=2, col=1
        )
        
        # Context
        fig.add_trace(
            go.Scatter(
                y=df['Context'],
                name='Context',
                line=dict(color='#ffaa00', width=2),
                fill='tozeroy',
                fillcolor='rgba(255, 170, 0, 0.1)'
            ),
            row=2, col=2
        )
        
        # Estilo global
        fig.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0, 20, 40, 0.3)',
            font=dict(family="Rajdhani, monospace", color="#00ffff", size=11),
            showlegend=False,
            height=500,
            margin=dict(l=40, r=40, t=50, b=40)
        )
        
        # Estilo de ejes
        fig.update_xaxes(
            gridcolor='rgba(0, 255, 255, 0.1)',
            showgrid=True,
            zeroline=False
        )
        
        fig.update_yaxes(
            gridcolor='rgba(0, 255, 255, 0.1)',
            showgrid=True,
            zeroline=False,
            range=[0, 100]
        )
        
        # Rango especial para Context
        fig.update_yaxes(range=[0, 200], row=2, col=2)
        
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
        
    except ImportError:
        st.warning("Plotly not installed. Using fallback charts.")
        # Fallback a st.line_chart
        df_simple = pd.DataFrame({
            "CPU": metrics_history["cpu"][-hours_range:],
            "RAM": metrics_history["ram"][-hours_range:],
            "GPU": metrics_history["gpu_usage"][-hours_range:]
        })
        st.line_chart(df_simple)

else:
    st.markdown("""
    <div class="custom-alert alert-info">
        ℹ️ <strong>INFO:</strong> Insufficient data for analytics. Metrics will appear as data accumulates.
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# SYSTEM STATUS - COMPACTO
# ══════════════════════════════════════════════════════════

st.markdown('<div class="section-header">SYSTEM STATUS</div>', unsafe_allow_html=True)

col_status1, col_status2 = st.columns(2)

with col_status1:
    st.markdown('<div class="glow-card">', unsafe_allow_html=True)
    st.markdown("**HARDWARE STATUS**", unsafe_allow_html=True)
    
    if gpu:
        gpu_status = "online" if gpu['temp'] < 75 else "warning"
        st.markdown(f"""
        <div class="metric-row">
            <span class="metric-label-compact">{status_indicator(gpu_status)} GPU</span>
            <span class="metric-value-compact">{gpu['name']}</span>
        </div>
        """, unsafe_allow_html=True)
    
    cpu_status = "online" if cpu_temp and cpu_temp < 70 else "warning"
    st.markdown(f"""
    <div class="metric-row">
        <span class="metric-label-compact">{status_indicator(cpu_status)} CPU Temp</span>
        <span class="metric-value-compact">{cpu_temp:.1f}°C if cpu_temp else 'N/A'}</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with col_status2:
    st.markdown('<div class="glow-card">', unsafe_allow_html=True)
    st.markdown("**SERVICES STATUS**", unsafe_allow_html=True)
    
    openclaw_status = "online" if os.path.exists("/home/alan/.openclaw") else "offline"
    st.markdown(f"""
    <div class="metric-row">
        <span class="metric-label-compact">{status_indicator(openclaw_status)} OpenClaw</span>
        <span class="metric-value-compact">{'ACTIVE' if openclaw_status == 'online' else 'OFFLINE'}</span>
    </div>
    """, unsafe_allow_html=True)
    
    lm_status = "online" if os.path.exists("/home/alan/.lmstudio") else "offline"
    st.markdown(f"""
    <div class="metric-row">
        <span class="metric-label-compact">{status_indicator(lm_status)} LM Studio</span>
        <span class="metric-value-compact">{'ACTIVE' if lm_status == 'online' else 'OFFLINE'}</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# TASKS PANEL - COMPACTO
# ══════════════════════════════════════════════════════════

st.markdown('<div class="section-header">MISSION CONTROL</div>', unsafe_allow_html=True)

with st.expander("📋 TASKS MANAGER", expanded=False):
    tasks = load_tasks()
    pending = sum(1 for t in tasks if not t["completed"])
    completed = sum(1 for t in tasks if t["completed"])
    
    st.markdown(f"**Status:** {pending} pending | {completed} completed")
    
    for task in tasks:
        col_check, col_text, col_del = st.columns([0.1, 0.8, 0.1])
        
        with col_check:
            if st.checkbox("", value=task["completed"], key=f"task_{task['id']}"):
                tasks = toggle_task(task['id'])
                st.rerun()
        
        with col_text:
            text_style = "text-decoration: line-through; opacity: 0.5;" if task["completed"] else ""
            st.markdown(f"<span style='{text_style}'>{task['text']}</span>", unsafe_allow_html=True)
        
        with col_del:
            if st.button("🗑️", key=f"del_{task['id']}"):
                delete_task(task['id'])
                st.rerun()
    
    # Add new task
    with st.form("add_task"):
        new_task = st.text_input("New Mission", placeholder="Enter task...")
        if st.form_submit_button("➕ ADD TASK"):
            if new_task.strip():
                add_task(new_task.strip())
                st.rerun()

# ══════════════════════════════════════════════════════════
# COMMUNICATION INTERFACE
# ══════════════════════════════════════════════════════════

st.markdown('<div class="section-header">COMMUNICATION INTERFACE</div>', unsafe_allow_html=True)

with st.expander("💬 CHAT WITH CHARLI", expanded=False):
    st.markdown("*Integrated chat interface (requires OpenClaw API)*")
    
    if "charli_messages" not in st.session_state:
        st.session_state.charli_messages = []
    
    for msg in st.session_state.charli_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    
    if prompt := st.chat_input("Send message to CHARLI..."):
        st.session_state.charli_messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            response = "⚠️ Chat API not configured. This is a placeholder."
            st.markdown(response)
        
        st.session_state.charli_messages.append({"role": "assistant", "content": response})

# ══════════════════════════════════════════════════════════
# 3D STUDIO PANEL
# ══════════════════════════════════════════════════════════

with st.expander("🎨 3D AUTO STUDIO", expanded=False):
    st.markdown("*3D model processing pipeline*")
    
    if os.path.exists(STUDIO_DIR):
        modelos_dir = f"{STUDIO_DIR}/Modelos"
        if os.path.exists(modelos_dir):
            models = [f for f in os.listdir(modelos_dir) if f.endswith('.stl')]
            st.markdown(f"**Queue:** {len(models)} models")
        else:
            st.markdown("**Queue:** 0 models")
    else:
        st.markdown("""
        <div class="custom-alert alert-warning">
            ⚠️ 3D Studio directory not found
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════

st.markdown("---")
st.markdown(f"""
<div style="text-align: center; color: rgba(0, 255, 255, 0.5); font-size: 0.8em; font-family: 'Orbitron', sans-serif; margin-top: 30px;">
    CHARLI QUANTUM CORE v5.0 // JARVIS INTERFACE // {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    <br>
    <span style="font-size: 0.8em; opacity: 0.6;">SYSTEM OPERATIONAL // ALL MODULES ONLINE</span>
</div>
""", unsafe_allow_html=True)
