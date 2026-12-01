from pathlib import Path

import numpy as np
import torch


ROOT = Path(__file__).resolve().parent
DATOS_DIR = ROOT / "datos"
MODELOS_DIR = ROOT / "modelos"
RESULTADOS_DIR = ROOT / "resultados"

TOTAL_ENVIOS = 1_000_000
EJECUTAR_CNN = True
VARIABLES = [
    "distancia_km",
    "peso_kg",
    "trafico",
    "preparacion_horas",
    "paquetes",
]


def configurar_semillas():
    np.random.seed(42)
    torch.manual_seed(42)


def crear_directorios():
    DATOS_DIR.mkdir(parents=True, exist_ok=True)
    MODELOS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTADOS_DIR.mkdir(parents=True, exist_ok=True)