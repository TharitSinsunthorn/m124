#!/usr/bin/env python3
"""Encrypt message.txt into docs/message.enc and print the secret link.

Usage: python3 lock.py

Run it after every edit of message.txt, then commit and push. The key is kept
in .story-key (never committed), so the link and QR code stay the same.
"""
import base64
import os
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent
SITE = "https://tharitsinsunthorn.github.io/m124/"
KEY_FILE = ROOT / ".story-key"

if not KEY_FILE.exists():
    KEY_FILE.write_text(base64.urlsafe_b64encode(os.urandom(16)).decode().rstrip("="))
    KEY_FILE.chmod(0o600)
key_text = KEY_FILE.read_text().strip()
key = base64.urlsafe_b64decode(key_text + "=" * (-len(key_text) % 4))

iv = os.urandom(12)
data = iv + AESGCM(key).encrypt(iv, (ROOT / "message.txt").read_bytes(), None)
(ROOT / "docs" / "message.enc").write_text(base64.b64encode(data).decode())
print("Wrote docs/message.enc")
print("Secret link:", SITE + "#k=" + key_text)
