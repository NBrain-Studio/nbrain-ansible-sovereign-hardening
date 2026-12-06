from pathlib import Path

def verify_collection_layout(root: Path) -> bool:
    return (root / "galaxy.yml").is_file() and (root / "roles/nca_ecc2_hardening/tasks/main.yml").is_file()
