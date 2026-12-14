#!/usr/bin/env python3
"""
Phone exit-node routing helper (Tailscale).

Routes yt-dlp YouTube extractions/downloads through the owner's phone when
Tailscale is active (`PHONE_EXIT_NODE`), then immediately parks the exit node
afterward so Whisper/EdgeTTS/YouTube uploads stay on GitHub's fast network.

CLI (used by GitHub Actions):
  python3 -m ccf.phone_route resolve [NODE] -> prints "<node> <online|offline>"
"""

import contextlib
import json
import os
import subprocess
import sys
import time
from typing import Any, Callable, Dict, Iterator, Optional

_phone_on = False
_phone_wait_left: Optional[float] = None


def tailscale_status() -> Optional[Dict[str, Any]]:
    try:
        res = subprocess.run(["tailscale", "status", "--json"], capture_output=True, text=True, timeout=20)
        if res.returncode != 0 or not res.stdout.strip():
            return None
        return json.loads(res.stdout)
    except Exception:
        return None


def _matches(peer: Dict[str, Any], node: str) -> bool:
    n = node.strip().lower().rstrip(".")
    if not n:
        return False
    ips = [str(ip).lower() for ip in (peer.get("TailscaleIPs") or [])]
    host = str(peer.get("HostName") or "").lower()
    dns = str(peer.get("DNSName") or "").lower().rstrip(".")
    return n in ips or n == host or n == dns or (bool(dns) and dns.split(".")[0] == n)


def find_peer(status: Optional[Dict[str, Any]], node: str) -> Optional[Dict[str, Any]]:
    for peer in ((status or {}).get("Peer") or {}).values():
        if isinstance(peer, dict) and _matches(peer, node):
            return peer
    return None


def is_online(status: Optional[Dict[str, Any]], node: str) -> bool:
    peer = find_peer(status, node)
    return bool(peer and peer.get("Online"))


def resolve_exit_node(status: Optional[Dict[str, Any]], preferred: str = "") -> Optional[str]:
    """The configured node, else an online exit node, else any (offline) exit-node peer."""
    if preferred.strip():
        return preferred.strip()
    peers = [p for p in ((status or {}).get("Peer") or {}).values() if isinstance(p, dict) and p.get("ExitNodeOption")]
    peers.sort(key=lambda p: not p.get("Online"))
    for p in peers:
        ips = p.get("TailscaleIPs") or []
        if ips:
            return str(ips[0])
    return None


def wait_until_online(
    node: str,
    max_wait_seconds: float,
    status_fn: Optional[Callable[[], Optional[Dict[str, Any]]]] = None,
    sleep_fn: Callable[[float], None] = time.sleep,
    clock: Callable[[], float] = time.monotonic,
    poll_seconds: float = 20.0,
) -> bool:
    """Polls until the node is online or max_wait_seconds passes. True when online."""
    status_fn = status_fn or tailscale_status
    start = clock()
    announced = False
    while True:
        if is_online(status_fn(), node):
            if announced:
                print(f"📱 Phone exit node {node} is online after {(clock() - start) / 60:.1f} min.", flush=True)
            return True
        left = max_wait_seconds - (clock() - start)
        if left <= 0:
            return False
        if not announced:
            print(f"📱 Phone exit node {node} is offline; waiting up to {max_wait_seconds / 60:.0f} min for it...", flush=True)
            announced = True
        sleep_fn(min(poll_seconds, left))


def wait_budget_seconds() -> float:
    try:
        return max(float(os.environ.get("PHONE_WAIT_MINUTES", "10") or 10), 0.0) * 60.0
    except ValueError:
        return 600.0


def _offline_stamp_path() -> str:
    base = os.environ.get("RUNNER_TEMP") or os.environ.get("TMPDIR") or "/tmp"
    return os.path.join(base, "chatclip_phone_offline_until")


def _phone_ready(node: str) -> bool:
    global _phone_wait_left
    if _phone_wait_left is None:
        _phone_wait_left = wait_budget_seconds()
    # Offline stamp shared across subprocesses in this run: wait once per run,
    # not once per clip. Expires after the wait budget, so a later run retries.
    try:
        with open(_offline_stamp_path(), encoding="utf-8") as f:
            if float(f.read().strip() or 0) > time.time():
                return False
    except Exception:
        pass
    t0 = time.monotonic()
    ok = wait_until_online(node, _phone_wait_left)
    _phone_wait_left = max(_phone_wait_left - (time.monotonic() - t0), 0.0)
    if not ok:
        print(f"⚠️ Phone exit node {node} still offline; falling back to cookies + PO token.", flush=True)
        try:
            with open(_offline_stamp_path(), "w", encoding="utf-8") as f:
                f.write(str(time.time() + wait_budget_seconds()))
        except Exception:
            pass
    return ok


def set_route(on: bool) -> bool:
    """Enables or clears the Tailscale exit-node route safely (never routes to an offline node)."""
    global _phone_on
    node = os.environ.get("PHONE_EXIT_NODE", "").strip()
    if not node:
        _phone_on = False
        return False
    if on and not _phone_ready(node):
        _phone_on = False
        return False
    if not on and not _phone_on:
        return False
    cmd = ["sudo", "tailscale", "set", f"--exit-node={node if on else ''}"]
    if on:
        cmd.append("--exit-node-allow-lan-access=true")
    try:
        res = subprocess.run(cmd, capture_output=True, timeout=30)
        if on and res.returncode != 0:
            print(f"⚠️ Could not enable phone route (exit {res.returncode}); falling back to cookies + PO token.", flush=True)
            _phone_on = False
            return False
        if on:
            time.sleep(2)
        _phone_on = on
        return on
    except Exception as exc:
        print(f"⚠️ Could not switch phone route: {exc}", flush=True)
        _phone_on = False
        return False


def is_active() -> bool:
    return _phone_on


@contextlib.contextmanager
def route_scope() -> Iterator[bool]:
    """Routes traffic through the phone exit node during a YouTube operation, then parks it."""
    active = set_route(True)
    try:
        yield active
    finally:
        set_route(False)


def main(argv) -> int:
    if len(argv) >= 2 and argv[1] == "resolve":
        status = tailscale_status()
        node = resolve_exit_node(status, argv[2] if len(argv) > 2 else os.environ.get("TS_EXIT_NODE", ""))
        if node:
            print(f"{node} {'online' if is_online(status, node) else 'offline'}")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
