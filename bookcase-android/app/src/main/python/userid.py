# -*- coding: utf-8 -*-
"""用户 ID：格式 BC-XXXX-XXXX-XXXX-XXX，最后一段是校验位。

ID 只用来判断“进度包是不是本人的”，不是密码；带校验位是为了防止随手编一个撞上。
"""

import hashlib
import re
import secrets

import scan as lib

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # 去掉容易混淆的 I/O/0/1
SALT = "|bookcase-id-v1"
PATTERN = re.compile(r"^BC-[A-Z2-9]{4}-[A-Z2-9]{4}-[A-Z2-9]{4}-[A-Z2-9]{3}$")


def _checksum(body12):
    h = hashlib.sha256((body12 + SALT).encode("utf-8")).digest()
    return "".join(ALPHABET[b % len(ALPHABET)] for b in h[:3])


def generate():
    body = "".join(secrets.choice(ALPHABET) for _ in range(12))
    groups = "-".join(body[i:i + 4] for i in range(0, 12, 4))
    return f"BC-{groups}-{_checksum(body)}"


def normalize(raw):
    s = re.sub(r"\s+", "", (raw or "")).upper()
    return s


def is_valid(raw):
    s = normalize(raw)
    if not PATTERN.match(s):
        return False
    body = s[3:].replace("-", "")[:12]
    return s.endswith(_checksum(body))


def get_id(conn):
    row = conn.execute("SELECT value FROM settings WHERE key='user_id'").fetchone()
    return (row["value"] if row else "") or ""


def set_id(conn, value):
    conn.execute(
        "INSERT INTO settings (key, value) VALUES ('user_id', ?) "
        "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
        (value,),
    )
