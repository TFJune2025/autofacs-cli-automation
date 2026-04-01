"""
AutoFACS CLI Automation: Public Example Configuration

This module is a public-facing example of how a governed CLI automation repo can
structure configuration for boundary-aware engineering work.

It reflects patterns that are safe to show publicly:
- repository-relative path resolution
- explicit workspace and data tiers
- task-template metadata
- run flags and logging defaults
- helper accessors for local artifacts
- shell-friendly path accessors

It intentionally avoids private details such as credentials, secret vault logic,
cloud folder IDs, token paths, or internal infrastructure topology.

Related docs:
- ../README.md
- ../docs/README.md
- ../docs/architecture.md
- ../docs/prompt-library.md
- ../docs/public-safe-boundaries.md
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Iterable, Optional


# --- Project root and common directories ---
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = PROJECT_ROOT / "docs"
EXAMPLES_DIR = PROJECT_ROOT / "examples"
LOGS_DIR = PROJECT_ROOT / "logs"
DATA_DIR = PROJECT_ROOT / "data"
TOOLS_DIR = PROJECT_ROOT / "tools"
SRC_DIR = PROJECT_ROOT / "src"
CONFIGS_DIR = PROJECT_ROOT / "configs"
ARCHIVE_DIR = PROJECT_ROOT / "archive"
LOCAL_WORKSPACE_DIR = PROJECT_ROOT / "local_workspace"

# Local workspace tiers (public-safe structural example)
LOCAL_RAW_DATA_DIR = LOCAL_WORKSPACE_DIR / "00_raw_data"
LOCAL_CURATED_DIR = LOCAL_WORKSPACE_DIR / "01_curated_data"
LOCAL_FEATURE_STORE_DIR = LOCAL_WORKSPACE_DIR / "02_feature_store"
LOCAL_EXPERIMENTS_DIR = LOCAL_WORKSPACE_DIR / "03_experiments"
LOCAL_ARTIFACTS_DIR = LOCAL_WORKSPACE_DIR / "04_artifacts"
LOCAL_EVALUATION_DIR = LOCAL_WORKSPACE_DIR / "05_evaluation"


# --- Optional environment file loading ---
# Public example only. Real projects may use a private vault or external secret store.
ENV_FILE = PROJECT_ROOT / ".env"


# --- Execution backend ---
# Public example of dynamic backend selection.
# For Apple Silicon–first projects, mps may be preferred when available.
DEFAULT_BACKEND = os.getenv("AF_BACKEND", "cpu")
PREFERRED_BACKENDS = ("mps", "cpu")


# --- Boundary-aware resource model ---
# Treat remote or mount-backed resources as explicit boundaries.
MOUNT_POINT = PROJECT_ROOT / "data_lake"
RESOURCE_INDEX_NAME = os.getenv("AF_RESOURCE_INDEX", "resource_manifest.csv")
RESOURCE_INDEX_PATH = PROJECT_ROOT / RESOURCE_INDEX_NAME
REMOTE_RESOURCE_ROOT = Path(os.getenv("AF_REMOTE_ROOT", str(PROJECT_ROOT / "mnt" / "remote")))

# Generic examples of restricted paths that automation should not roam through casually.
FORBIDDEN_AGENT_PATHS = (
    MOUNT_POINT / "private_research",
    MOUNT_POINT / "sensitive_archive",
)

# Public-safe remote data tiers
REMOTE_MANIFEST_DIR = MOUNT_POINT / "_manifests"
REMOTE_RAW_DATA_DIR = MOUNT_POINT / "00_raw_data"
REMOTE_CURATED_DIR = MOUNT_POINT / "01_curated_data"
REMOTE_FEATURE_STORE_DIR = MOUNT_POINT / "02_feature_store"
REMOTE_EXPERIMENTS_DIR = MOUNT_POINT / "03_experiments"
REMOTE_ARTIFACTS_DIR = MOUNT_POINT / "04_artifacts"
REMOTE_EVALUATION_DIR = MOUNT_POINT / "05_evaluation"
REMOTE_ARCHIVE_DIR = MOUNT_POINT / "99_archive"


# --- Run flags ---
RUN_FLAGS = {
    "run_inference": True,
    "prepare_datasets": False,
    "use_external_curations": True,
    "require_human_review_for_changes": True,
}


# --- Public-safe label definitions ---
# These are safe to publish at the category level for a facial-expression project.
RELEVANT_CLASSES = [
    "anger",
    "contempt",
    "disgust",
    "fear",
    "happiness",
    "neutral",
    "questioning",
    "sadness",
    "surprise",
    "neutral_speech",
    "speech_action",
]
IRRELEVANT_CLASSES = ["hard_case"]
ALL_MODEL_CLASSES = RELEVANT_CLASSES + IRRELEVANT_CLASSES

LABEL2ID_S1 = {"irrelevant": 0, "relevant": 1}
ID2LABEL_S1 = {0: "irrelevant", 1: "relevant"}
ID2LABEL_STAGE2 = {i: label for i, label in enumerate(ALL_MODEL_CLASSES)}
LABEL2ID_STAGE2 = {label: i for i, label in enumerate(ALL_MODEL_CLASSES)}


# --- Model metadata ---
BASE_MODEL_NAME = "vision-transformer-base"
MODEL_IMAGE_SIZE = (224, 224)
NORMALIZATION_MEAN = [0.485, 0.456, 0.406]
NORMALIZATION_STD = [0.229, 0.224, 0.225]

# Public-safe artifact locations
MODELS_DIR = LOCAL_ARTIFACTS_DIR / "models"
MANIFEST_BACKUP_DIR = DATA_DIR / "manifests"
SCHEMA_DIR = SRC_DIR / "schema"
GOLDEN_SCHEMA_PATH = SCHEMA_DIR / "golden_schema.py"


# --- Governance and automation thresholds ---
MAX_FILE_SIZE_MB = 100
FORBIDDEN_EXTENSIONS = {".csv", ".run"}
SYNC_THRESHOLD_HOURS = 24

SESSION_POLICY = {
    "single_mode_only": True,
    "named_file_scope_preferred": True,
    "read_before_write": True,
    "diagnosis_implementation_separation": True,
    "mandatory_log_proof": True,
    "prune_fragile_paths_from_search": True,
    "human_review_required_for_changes": True,
    "non_destructive_workflow": True,
}

TASK_TEMPLATES = {
    "shared_forward": "Common session front matter and narrowing rules.",
    "audit_evidence": "Read-only inspection and factual reporting.",
    "corrective_doc_tracker": "Correction of overstated wording or certainty drift.",
    "implementation": "Narrow change after evidence is established.",
    "refactor": "Behavior-preserving cleanup of a narrow surface.",
    "governance_probe": "Read-only check of active governance surfaces.",
}


# --- Logging defaults ---
SESSION_LOG_DIR = LOGS_DIR
SESSION_LOG_PREFIX = "af_session_"
LOG_FORMAT = "markdown"
LOG_HEADERS = ("ACTIONS_TAKEN", "REASONING", "FILES_TOUCHED")


# --- Helper accessors ---
def get_default_backend() -> str:
    """Return the configured default execution backend."""
    return DEFAULT_BACKEND


def get_resource_index_path() -> Path:
    """Return the local manifest or index path used for resource lookup."""
    return RESOURCE_INDEX_PATH


def get_session_log_dir() -> Path:
    """Return the directory intended for session-log output."""
    return SESSION_LOG_DIR


def get_latest_model(directory: Path = MODELS_DIR, suffixes: Iterable[str] = (".pth", ".safetensors")) -> Optional[Path]:
    """Return the most recently modified model artifact in a local directory."""
    if not directory.exists():
        return None

    candidates = [p for p in directory.iterdir() if p.is_file() and p.suffix in set(suffixes)]
    if not candidates:
        return None
    return max(candidates, key=lambda p: p.stat().st_mtime)


def discover_dual_models(base_dir: Path = MODELS_DIR) -> tuple[Optional[Path], Optional[Path]]:
    """Discover the latest stage-1 and stage-2 model artifacts from a local artifacts directory."""
    if not base_dir.exists():
        return None, None

    candidates = [p for p in base_dir.rglob("*.safetensors") if p.is_file()]
    if not candidates:
        candidates = [p for p in base_dir.rglob("*.pth") if p.is_file()]

    stage1 = [p for p in candidates if any(tag in p.name.lower() for tag in ("relevance", "stage1"))]
    stage2 = [p for p in candidates if any(tag in p.name.lower() for tag in ("emotion", "stage2"))]

    latest = lambda items: max(items, key=lambda p: p.stat().st_mtime) if items else None
    return latest(stage1), latest(stage2)


def get_live_models() -> tuple[Optional[Path], Optional[Path]]:
    """Public accessor for the currently discoverable local model artifacts."""
    return discover_dual_models()


# Deferred runtime values
LATEST_MODEL_PATH: Optional[Path] = None
LATEST_STAGE1_PATH: Optional[Path] = None
LATEST_STAGE2_PATH: Optional[Path] = None


# --- Shell interface ---
def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Public example config accessors")
    parser.add_argument("--get-project-root", action="store_true")
    parser.add_argument("--get-mount-point", action="store_true")
    parser.add_argument("--get-resource-index", action="store_true")
    parser.add_argument("--get-model-dir", action="store_true")
    return parser


def _emit_requested_value(args: argparse.Namespace) -> None:
    if args.get_project_root:
        print(str(PROJECT_ROOT), end="")
    elif args.get_mount_point:
        print(str(MOUNT_POINT), end="")
    elif args.get_resource_index:
        print(str(RESOURCE_INDEX_PATH), end="")
    elif args.get_model_dir:
        print(str(MODELS_DIR), end="")


if __name__ == "__main__":
    parser = _build_parser()
    parsed = parser.parse_args()
    _emit_requested_value(parsed)
