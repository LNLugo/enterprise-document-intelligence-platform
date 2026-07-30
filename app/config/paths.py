from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

VECTORSTORE_DIR = DATA_DIR / "vectorstore"

EVALUATION_DIR = PROJECT_ROOT / "evaluation"