#!/usr/bin/env python3
"""Generate SHA256 manifest - PR-000."""
from __future__ import annotations

import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from agent_sdlc.integrity import compute_dir_manifest, write_manifest, hmac_sha256_hex, sha256_prefixed


def main() -> int:
    """Generate MANIFEST.sha256 for the repository."""
    root = Path.cwd()
    output = root / "MANIFEST.sha256"

    security_profile = os.environ.get("AGENT_SDLC_SECURITY_PROFILE", "").lower() in ("1", "true", "yes")
    secret = os.environ.get("AGENT_SDLC_HMAC_SECRET")

    if security_profile and not secret:
        print("[FAIL] Security profile enabled but AGENT_SDLC_HMAC_SECRET not set", file=sys.stderr)
        return 1

    manifest = compute_dir_manifest(root)

    # Write manifest without HMAC first
    write_manifest(manifest, output)

    # Add HMAC if secret is provided
    if secret:
        content = output.read_text(encoding="utf-8").strip()
        hmac_hex = hmac_sha256_hex(content, secret)
        hmac_line = f"HMAC-SHA256 {hmac_hex}  _HMAC-SHA256"
        with open(output, "a", encoding="utf-8") as f:
            f.write(hmac_line + "\n")

    print(f"[OK] Manifest written to {output} ({len(manifest)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())