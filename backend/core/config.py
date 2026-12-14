import os
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parents[2]

try:
    from dotenv import load_dotenv
    _ENV_PATH = _PROJECT_ROOT / '.env'
    load_dotenv(_ENV_PATH)
except ImportError:
    pass

# API metadata
APP_TITLE="PARAKH-ATS"
APP_VERSION="1.0.0"
APP_DESCRIPTION='ANALYZE RESUME AGAINST JOB DESCRIPTION USING NLP+ML'

ALLOWED_ORIGINS=[
    'http://localhost:5173',
    'http://localhost:3000',
    'http://127.0.0.1:5173',
]

# file
MAX_FILE_SIZE_MB=5
MAX_FILE_SIZE_BYTES=MAX_FILE_SIZE_MB*1024*1024

# Supported MIME types and their short names
SUPPORTED_MIME_TYPES = {
    'application/pdf': 'pdf',
    'application/msword': 'doc',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document': 'docx',
}

SUPPORTED_EXTENSIONS={'.pdf','.doc','.docx'}

SPACY_MODEL_PRIMARY='en_core_web_md'
SPACY_MODEL_SECONDARY='"en_core_web_sm'
_FINETUNED_MODEL_DIR = _PROJECT_ROOT / 'ml-model' / 'finetuned-bert'
_DEFAULT_SENTENCE_TRANSFORMER = (
    str(_FINETUNED_MODEL_DIR) if _FINETUNED_MODEL_DIR.is_dir() else "all-MiniLM-L6-v2"
)
SENTENCE_TRANSFORMER_MODEL = os.getenv(
    "SENTENCE_TRANSFORMER_MODEL", _DEFAULT_SENTENCE_TRANSFORMER
)

# Score components weights this is business logic treated as config

SCORE_WEIGHTS={
    'foramtting':20,
    'keywords':25,
    'content':25,
    'skill_validation':15,
    'ats_compatibility':15,
}

JD_KEYWORD_WEIGHT=0.6
JD_SEMANTIC_WEIGHTS=0.4

SUPABASE_URL        = os.getenv('SUPABASE_URL', '')
SUPABASE_KEY        = os.getenv('SUPABASE_KEY', '')
SUPABASE_ANON_KEY   = os.getenv('SUPABASE_ANON_KEY', '')
SUPABASE_JWT_SECRET = os.getenv('SUPABASE_JWT_SECRET', '')
GROQ_API_KEY        = os.getenv('GROQ_API_KEY', '')