"""Canonical JSON, SHA256, HMAC integrity functions."""
from __future__ import annotations

import hashlib
import hmac
import json
import os
from pathlib import Path
from typing import Any


def canonical_json(data: Any) -> str:
    """Serialize to canonical JSON: sorted keys, no whitespace, UTF-8."""
    return json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )


def sha256_hex(data: str | bytes) -> str:
    """Return SHA256 as hex string."""
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def sha256_prefixed(data: str | bytes) -> str:
    """Return SHA256 in 'sha256:<hex>' format."""
    return f"sha256:{sha256_hex(data)}"


def hmac_sha256_hex(data: str | bytes, secret: str | bytes) -> str:
    """Return HMAC-SHA256 as hex string."""
    if isinstance(data, str):
        data = data.encode("utf-8")
    if isinstance(secret, str):
        secret = secret.encode("utf-8")
    return hmac.new(secret, data, hashlib.sha256).hexdigest()


def hmac_sha256_prefixed(data: str | bytes, secret: str | bytes) -> str:
    """Return HMAC-SHA256 in 'hmac-sha256:<hex>' format."""
    return f"hmac-sha256:{hmac_sha256_hex(data, secret)}"


def sha256_hash(data: str | bytes) -> str:
    """Return SHA256 in 'sha256:<hex>' format (alias for sha256_prefixed)."""
    return sha256_prefixed(data)


def hmac_sha256(secret: str | bytes | None, data: str | bytes) -> str:
    """Return HMAC-SHA256 as raw hex. Raises ValueError if secret is empty.
    
    Args:
        secret: HMAC secret key. If None, reads from AGENT_SDLC_HMAC_SECRET env.
        data: Data to sign.
    """
    if secret is None:
        secret = get_hmac_secret()
    if not secret:
        raise ValueError("HMAC secret is required but not provided")
    if isinstance(secret, str):
        secret = secret.encode("utf-8")
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hmac.new(secret, data, hashlib.sha256).hexdigest()


def get_hmac_secret() -> str | None:
    """Get HMAC secret from environment variable."""
    return os.environ.get("AGENT_SDLC_HMAC_SECRET")


def sign_data(data: Any, secret: str | None = None) -> dict[str, str]:
    """Sign canonical JSON data with HMAC if secret provided."""
    canonical = canonical_json(data)
    result = {
        "canonical_json": canonical,
        "sha256": sha256_prefixed(canonical),
    }
    if secret is None:
        secret = get_hmac_secret()
    if secret:
        result["hmac"] = hmac_sha256_prefixed(canonical, secret)
    return result


def verify_signature(data: Any, expected: dict[str, str], secret: str | None = None) -> bool:
    """Verify data matches expected signature."""
    canonical = canonical_json(data)
    if expected.get("sha256") != sha256_prefixed(canonical):
        return False
    if secret is None:
        secret = get_hmac_secret()
    if "hmac" in expected:
        if not secret:
            return False
        return expected["hmac"] == hmac_sha256_prefixed(canonical, secret)
    return True


def require_hmac_secret(security_profile: bool = False) -> str:
    """Get HMAC secret, raise if required but missing."""
    secret = get_hmac_secret()
    if security_profile and not secret:
        raise ConfigurationError(
            "AGENT_SDLC_HMAC_SECRET is required by the security profile"
        )
    return secret or ""


class ConfigurationError(Exception):
    """Configuration error."""


def compute_file_hash(filepath: str | os.PathLike) -> str:
    """Compute SHA256 of file contents."""
    path = Path(filepath)
    content = path.read_bytes()
    return sha256_prefixed(content)


def compute_dir_manifest(root: str | os.PathLike, exclude_patterns: list[str] | None = None) -> dict[str, str]:
    """Compute SHA256 manifest for all files in directory."""
    if exclude_patterns is None:
        exclude_patterns = [
            "__pycache__",
            "*.pyc",
            "memory.db*",
            ".env*",
            ".git",
            "MANIFEST.sha256",
        ]
    
    root_path = Path(root)
    manifest = {}
    
    for file_path in root_path.rglob("*"):
        if file_path.is_file():
            rel = file_path.relative_to(root_path)
            rel_str = str(rel)
            
            # Check exclude patterns
            skip = False
            for pattern in exclude_patterns:
                if pattern.endswith("*"):
                    prefix = pattern[:-1]
                    if rel_str.startswith(prefix):
                        skip = True
                        break
                elif pattern in rel_str:
                    skip = True
                    break
            
            if not skip:
                manifest[rel_str] = compute_file_hash(file_path)
    
    return manifest


def write_manifest(manifest: dict[str, str], output_path: str | os.PathLike) -> None:
    """Write manifest in SHA256SUM format.
    
    SHA256 entries: <hex>  <filepath>
    HMAC entries: HMAC-SHA256 <hex>  <filepath>
    Always uses Unix line endings (\n) for cross-platform sha256sum compatibility.
    """
    out_path = Path(output_path)
    lines = []
    for filename, hash_val in sorted(manifest.items()):
        if hash_val.startswith("hmac-sha256:"):
            # HMAC entry: keep special format
            hex_val = hash_val.replace("hmac-sha256:", "")
            lines.append(f"HMAC-SHA256 {hex_val}  {filename}")
        else:
            # SHA256 entry: strip prefix
            clean_hash = hash_val.replace("sha256:", "")
            lines.append(f"{clean_hash}  {filename}")
    content = "\n".join(lines) + "\n"
    # Binary write to force Unix line endings on all platforms
    out_path.write_bytes(content.encode("utf-8"))

