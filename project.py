import json
import os
from typing import Dict, List, Optional
from cryptography.fernet import Fernet

DATA_FILE = os.environ.get("DATA_FILE", "vault.json")
KEY_FILE = os.environ.get("KEY_FILE", "secret.key")

def _ensure_key() -> bytes:
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        return key
    with open(KEY_FILE, "rb") as f:
        return f.read()

def _fernet() -> Fernet:
    return Fernet(_ensure_key())

def _read_store() -> Dict[str, str]:
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def _write_store(store: Dict[str, str]) -> None:
    with open(DATA_FILE, "w") as f:
        json.dump(store, f, indent=2, sort_keys=True)

def list_sites(search: Optional[str] = None) -> List[str]:
    store = _read_store()
    sites = sorted(store.keys())
    if search:
        q = search.lower().strip()
        sites = [s for s in sites if q in s.lower()]
    return sites

def store_password(site: str, password: str) -> None:
    site = site.strip()
    if not site:
        raise ValueError("Site name required")
    f = _fernet()
    token = f.encrypt(password.encode("utf-8")).decode("utf-8")
    store = _read_store()
    store[site] = token
    _write_store(store)

def retrieve_password(site: str) -> Optional[str]:
    store = _read_store()
    token = store.get(site)
    if not token:
        return None
    f = _fernet()
    try:
        return f.decrypt(token.encode("utf-8")).decode("utf-8")
    except Exception:
        return None

def delete_password(site: str) -> bool:
    store = _read_store()
    existed = site in store
    if existed:
        store.pop(site, None)
        _write_store(store)
    return existed

def update_password(site: str, new_password: str) -> None:
    if site not in _read_store():
        raise KeyError("Site does not exist")
    store_password(site, new_password)

def generate_password(length: int = 16) -> str:
    import secrets
    import string
    length = max(8, min(128, int(length or 16)))
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{};:,.?/"
    return "".join(secrets.choice(alphabet) for _ in range(length))

def mask_password(pwd: Optional[str]) -> Optional[str]:
    if not pwd:
        return None
    if len(pwd) <= 4:
        return "*" * len(pwd)
    return pwd[0] + "*" * (len(pwd) - 2) + pwd[-1]
