#!/usr/bin/env python3
"""Zero-dependency 6-locale internationalization catalog for `beonux.github.io`."""

from __future__ import annotations

import re

LOCALES: tuple[str, ...] = ("en-GB", "en-US", "fr-FR", "de-DE", "es-ES", "ja-JP")
POSIX_LOCALES: dict[str, str] = {
    "en-GB": "en_GB.UTF-8",
    "en-US": "en_US.UTF-8",
    "fr-FR": "fr_FR.UTF-8",
    "de-DE": "de_DE.UTF-8",
    "es-ES": "es_ES.UTF-8",
    "ja-JP": "ja_JP.UTF-8",
}

CATALOG: dict[str, dict[str, str]] = {
    "en-GB": {
        "status_ok": "beonux (beonux.github.io) verification passed: {0}",
        "status_fail": "beonux (beonux.github.io) verification failed: {0}",
        "checksum_ok": "SHA-256 checksum verified for {0}",
        "checksum_err": "Invalid SHA-256 checksum or unsafe path: {0}",
        "version_label": "beonux component beonux.github.io version {0}",
    },
    "en-US": {
        "status_ok": "beonux (beonux.github.io) verification passed: {0}",
        "status_fail": "beonux (beonux.github.io) verification failed: {0}",
        "checksum_ok": "SHA-256 checksum verified for {0}",
        "checksum_err": "Invalid SHA-256 checksum or unsafe path: {0}",
        "version_label": "beonux component beonux.github.io version {0}",
    },
    "fr-FR": {
        "status_ok": "Vérification beonux (beonux.github.io) réussie : {0}",
        "status_fail": "Échec de vérification beonux (beonux.github.io) : {0}",
        "checksum_ok": "Somme de contrôle SHA-256 vérifiée pour {0}",
        "checksum_err": "Somme SHA-256 invalide ou chemin non sécurisé : {0}",
        "version_label": "Composant beonux beonux.github.io version {0}",
    },
    "de-DE": {
        "status_ok": "beonux (beonux.github.io) Prüfung bestanden: {0}",
        "status_fail": "beonux (beonux.github.io) Prüfung fehlgeschlagen: {0}",
        "checksum_ok": "SHA-256-Prüfsumme verifiziert für {0}",
        "checksum_err": "Ungültige SHA-256-Prüfsumme oder unsicherer Pfad: {0}",
        "version_label": "beonux-Komponente beonux.github.io Version {0}",
    },
    "es-ES": {
        "status_ok": "Verificación de beonux (beonux.github.io) superada: {0}",
        "status_fail": "Verificación de beonux (beonux.github.io) fallida: {0}",
        "checksum_ok": "Suma SHA-256 verificada para {0}",
        "checksum_err": "Suma SHA-256 no válida o ruta insegura: {0}",
        "version_label": "Componente beonux beonux.github.io versión {0}",
    },
    "ja-JP": {
        "status_ok": "beonux (beonux.github.io) の検証に合格しました: {0}",
        "status_fail": "beonux (beonux.github.io) の検証に失敗しました: {0}",
        "checksum_ok": "{0} の SHA-256 チェックサムを検証しました",
        "checksum_err": "無効な SHA-256 チェックサムまたは安全でないパスです: {0}",
        "version_label": "beonux コンポーネント beonux.github.io バージョン {0}",
    },
}

_PLACEHOLDER_RE = re.compile(r"\{(\d+)\}")
SHA256_HEX_LEN = 64
MANIFEST_TOKENS = 2
ASCII_SPACE = 32
ASCII_DEL = 127
HEX_DIGITS = frozenset("0123456789abcdefABCDEF")


def resolve_locale(raw: str | None) -> str:
    """Normalize a BCP-47 or POSIX locale string to one of `LOCALES` (default `en-GB`)."""
    if not raw:
        return "en-GB"
    base = raw.strip().split(".")[0].split("@")[0].replace("_", "-").lower()
    mapping = {
        "en": "en-GB",
        "en-gb": "en-GB",
        "en-us": "en-US",
        "fr": "fr-FR",
        "fr-fr": "fr-FR",
        "de": "de-DE",
        "de-de": "de-DE",
        "es": "es-ES",
        "es-es": "es-ES",
        "ja": "ja-JP",
        "ja-jp": "ja-JP",
    }
    return mapping.get(base, "en-GB")


def translate(locale: str, key: str, *args: str) -> str:
    """Translate `key` in `locale` and substitute positional `{0}`, `{1}` placeholders."""
    loc = resolve_locale(locale)
    template = CATALOG[loc][key]
    for idx, val in enumerate(args):
        template = template.replace("{" + str(idx) + "}", str(val))
    return template


def extract_placeholders(template: str) -> list[int]:
    """Return sorted unique placeholder indices in `template`."""
    return sorted({int(m) for m in _PLACEHOLDER_RE.findall(template)})


def _is_unsafe_name(name: str) -> bool:
    """Return True when `name` is empty, traverses directories, or holds control bytes."""
    if not name or "/" in name or "\\" in name or ".." in name:
        return True
    return any(ord(c) < ASCII_SPACE or ord(c) == ASCII_DEL for c in name)


def validate_sha256_manifest(text: str) -> list[tuple[str, str]]:
    """Parse and strictly validate a SHA256SUMS manifest, rejecting path traversal."""
    entries: list[tuple[str, str]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) != MANIFEST_TOKENS:
            raise ValueError(f"malformed manifest line: {line}")
        digest, raw_name = parts
        if len(digest) != SHA256_HEX_LEN or any(c not in HEX_DIGITS for c in digest):
            raise ValueError("invalid sha256 digest")
        name = raw_name.lstrip("*")
        if _is_unsafe_name(name):
            raise ValueError(f"unsafe filename: {raw_name}")
        entries.append((digest.lower(), name))
    return entries
