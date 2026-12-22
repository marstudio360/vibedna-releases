"""Licence gate, second generation: the site signs a permit that expires, and this file checks the signature.

THE CANONICAL GATE since 2026-11-16 (the site signs permits since d6122aa). One source, copied into each package:
nobody edits a copy, they edit this file and repackage. The first gate is kept as license_gate.py.bak_v1_20261116.

WHY (owner 2026-11-16: "a subscription gives access to use, never ownership; who is not subscribed cannot use the
things; to own, they buy the lifetime"). The first gate kept a plain "yes" in a file:
  - offline, that yes was honoured with no age limit, so blocking our site after cancelling kept the tool for ever;
  - the file could be written by hand ({"valid": true}) and nothing was asked at all;
  - the yes was stored per key, not per product, so a yes for one product opened every other one for a day.
Here the site answers with a PERMIT: who (a hash of the key), what (the product), until when, and an Ed25519 signature.
This file holds only the PUBLIC key, so a permit cannot be made or edited on the buyer's machine.
  - A subscription permit is short (the site decides; 3 days): no renewal, no tool.
  - An owner's permit (bought once, or the lifetime) is long (the site decides; a year): owners are not bothered.
  - The permit is refreshed quietly every 12 hours while the machine is online.

WHAT IT STILL CANNOT DO, stated plainly: this runs on the buyer's machine, so a person who opens the file can delete
the check. What cannot be copied is what runs on our side.

USAGE (unchanged from the first gate):
    from license_gate import is_paid, UPGRADE_MSG
    if not is_paid("my-product-slug"):
        return UPGRADE_MSG
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import platform
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

PRODUCT_SLUG = os.environ.get("VIBEDNA_PRODUCT_SLUG", "").strip()
PRODUCT_NAME = os.environ.get("VIBEDNA_PRODUCT_NAME", "").strip() or "this product"
SITE = "https://vibedna.ai"          # fixed on purpose: a variable here let any server that says yes unlock the product
PERMIT_KEY_HEX = "3849784545c63b726748062611d14a5487a038881eb5b8bdbc1de393a448f8c1"   # the site's permit PUBLIC key (vault: vibedna-license-permit-signing)

_CACHE_FILE = Path(os.environ.get("VIBEDNA_HOME", str(Path.home() / ".vibedna"))) / "license_permits.json"
_REFRESH_S = 12 * 60 * 60            # ask again this often while online
_SKEW_S = 10 * 60                    # clocks are never exact
_ROLLBACK_S = 24 * 60 * 60           # the clock went back more than this since the last yes: the stored permit is not trusted
_MEMO_S = 10 * 60                    # a yes with no permit (signing off on our side) counts for this long, in this process only
_memo: dict = {}

KEY_VAR = "VIBEDNA_LICENSE_KEY"
OLD_KEY_VAR = "MCPIZE_LICENSE_KEY"   # the first name, from when the tools were sold on a marketplace; read forever so no buyer breaks

UPGRADE_MSG = (
    f"This tool needs a licence for {PRODUCT_NAME}. Get it at {SITE}/store, then put "
    "the key from your purchase email (with a membership: the email that welcomed you to the plan) "
    f"into this tool's settings or its .env as {KEY_VAR}."
)


def licence_key() -> str:
    """The buyer's key under the current name or the first one. Each name is filled from the other, so code of a product
    that still reads the first name keeps working for a buyer who followed the new instructions, and the other way round."""
    new = os.environ.get(KEY_VAR, "").strip()
    old = os.environ.get(OLD_KEY_VAR, "").strip()
    key = new or old
    if key:
        if not new:
            os.environ[KEY_VAR] = key
        if not old:
            os.environ[OLD_KEY_VAR] = key
    return key


licence_key()

# ── Ed25519 signature check (RFC 8032 reference math), standard library only ─────────────────────
_p = 2**255 - 19
_L = 2**252 + 27742317777372353535851937790883648493
_d = -121665 * pow(121666, _p - 2, _p) % _p
_SQRT_M1 = pow(2, (_p - 1) // 4, _p)


def _add(P, Q):
    A, B = (P[1] - P[0]) * (Q[1] - Q[0]) % _p, (P[1] + P[0]) * (Q[1] + Q[0]) % _p
    C, D = 2 * P[3] * Q[3] * _d % _p, 2 * P[2] * Q[2] % _p
    E, F, G, H = B - A, D - C, D + C, B + A
    return (E * F % _p, G * H % _p, F * G % _p, E * H % _p)


def _mul(s, P):
    Q = (0, 1, 1, 0)
    while s > 0:
        if s & 1:
            Q = _add(Q, P)
        P = _add(P, P)
        s >>= 1
    return Q


def _recover_x(y, sign):
    if y >= _p:
        return None
    x2 = (y * y - 1) * pow(_d * y * y + 1, _p - 2, _p)
    if x2 == 0:
        return None if sign else 0
    x = pow(x2, (_p + 3) // 8, _p)
    if (x * x - x2) % _p != 0:
        x = x * _SQRT_M1 % _p
    if (x * x - x2) % _p != 0:
        return None
    if (x & 1) != sign:
        x = _p - x
    return x


def _decompress(s: bytes):
    if len(s) != 32:
        return None
    y = int.from_bytes(s, "little")
    sign = y >> 255
    y &= (1 << 255) - 1
    x = _recover_x(y, sign)
    return None if x is None else (x, y, 1, x * y % _p)


_G = (lambda y: (_recover_x(y, 0), y, 1, _recover_x(y, 0) * y % _p))(4 * pow(5, _p - 2, _p) % _p)


def _ed_verify(public: bytes, msg: bytes, sig: bytes) -> bool:
    if len(public) != 32 or len(sig) != 64:
        return False
    A, R = _decompress(public), _decompress(sig[:32])
    if A is None or R is None:
        return False
    s = int.from_bytes(sig[32:], "little")
    if s >= _L:
        return False
    h = int.from_bytes(hashlib.sha512(sig[:32] + public + msg).digest(), "little") % _L
    left, right = _mul(s, _G), _add(R, _mul(h, A))
    return (left[0] * right[2] - right[0] * left[2]) % _p == 0 and (left[1] * right[2] - right[1] * left[2]) % _p == 0


# ── Permits ───────────────────────────────────────────────────────────────────────────────────────
def key_hash(key: str) -> str:
    return hashlib.sha256(key.encode("utf-8")).hexdigest()[:24]


def machine_id() -> str:
    """A stable name for this machine that says nothing about it. The site counts these per key."""
    raw = "%s|%s|%s" % (platform.node(), platform.system(), uuid.getnode())
    return hashlib.sha256(raw.encode("utf-8", "replace")).hexdigest()[:16]


def _b64d(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def read_permit(permit: str, key: str, slug: str, now: float) -> dict | None:
    """The permit's contents when it is ours, for this key, this product, this machine and not expired; else None."""
    if not PERMIT_KEY_HEX or not isinstance(permit, str):
        return None
    try:
        ver, body, sig = permit.split(".")
        if ver != "v1":
            return None
        if not _ed_verify(bytes.fromhex(PERMIT_KEY_HEX), ("v1." + body).encode("ascii"), _b64d(sig)):
            return None
        p = json.loads(_b64d(body).decode("utf-8"))
    except Exception:
        return None
    if not isinstance(p, dict) or p.get("k") != key_hash(key) or p.get("s") != slug:
        return None
    if p.get("m") and p["m"] != machine_id():
        return None
    try:
        if float(p["exp"]) <= now or float(p.get("iat", 0)) > now + _SKEW_S:
            return None
    except (KeyError, TypeError, ValueError):
        return None
    return p


def _cache() -> dict:
    try:
        d = json.loads(_CACHE_FILE.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _save(d: dict) -> None:
    try:
        _CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
        _CACHE_FILE.write_text(json.dumps(d), encoding="utf-8")
        os.chmod(_CACHE_FILE, 0o600)
    except Exception:
        pass


def _ask(key: str, slug: str, timeout: float = 6.0):
    """(True, permit or None), (False, None), or (None, None) when the network is the problem rather than the key."""
    try:
        req = urllib.request.Request(
            f"{SITE}/api/license/validate",
            data=json.dumps({"license_key": key, "slug": slug, "machine": machine_id(), "permit": 1}).encode(),
            method="POST",
            headers={"Content-Type": "application/json", "User-Agent": f"vibedna-license/2 ({slug or 'mcp'})"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = json.loads(r.read().decode("utf-8", "replace"))
        if body.get("valid"):
            return True, body.get("permit") if isinstance(body.get("permit"), str) else None
        return False, None
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError, ValueError):
        return None, None


def _stored(key: str, slug: str, now: float):
    c = _cache()
    ck = key_hash(key) + "|" + slug
    e = c.get(ck) if isinstance(c.get(ck), dict) else {}
    rolled_back = float(e.get("seen", 0) or 0) > now + _ROLLBACK_S
    p = None if rolled_back else read_permit(e.get("permit", ""), key, slug, now)
    return c, ck, e, p


def check_tier(slug: str = "") -> str:
    key = licence_key()
    if not key or not key.startswith("vbd_"):
        return "free"
    slug = slug or PRODUCT_SLUG
    now = time.time()
    c, ck, e, p = _stored(key, slug, now)
    asked = float(e.get("asked", 0) or 0)
    if p and 0 <= now - asked < _REFRESH_S:
        return "paid"
    memo = _memo.get(ck)
    if not p and memo and 0 <= now - memo < _MEMO_S:
        return "paid"

    answer, permit = _ask(key, slug)
    if answer is True:
        if permit and read_permit(permit, key, slug, now):
            c[ck] = {"permit": permit, "asked": now, "seen": now}
            _save(c)
        else:
            # The site said yes and gave no permit this file can check (signing switched off on our side). It counts for
            # this process only and is never written, so a file made by hand still opens nothing.
            _memo[ck] = now
        return "paid"
    if answer is False:
        _memo.pop(ck, None)
        if ck in c:
            c.pop(ck, None)
            _save(c)
        return "free"
    # Network problem: a permit that is still good is honoured until it expires; nothing is ever invented.
    return "paid" if p else "free"


def is_paid(slug: str = "") -> bool:
    return check_tier(slug) == "paid"


def status(slug: str = "") -> dict:
    """For a tool's own licence_status answer: licensed or not, as owner or as subscriber, and until when without the site."""
    key = licence_key()
    slug = slug or PRODUCT_SLUG
    ok = is_paid(slug)
    out = {"licensed": ok, "key_present": bool(key)}
    if ok and key:
        _, _, _, p = _stored(key, slug, time.time())
        if p:
            out["as"] = "owner" if p.get("own") == "own" else "subscriber"
            out["works_offline_until"] = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(float(p["exp"])))
    return out
