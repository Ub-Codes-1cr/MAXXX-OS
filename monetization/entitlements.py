"""Offline-friendly entitlement helper for MAXXX-OS (stdlib only)."""
import json
from datetime import datetime, timezone
from pathlib import Path

CONFIG = json.loads((Path(__file__).parent / "config.json").read_text(encoding="utf-8"))
STATE_FILE = Path.home() / ".ubm-maxxxos.json"


def load_state():
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            pass
    return {"plan": "free", "license_key": "", "trial_started": None}


def save_state(state):
    try:
        STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")
    except OSError:
        pass
    return state


def effective_plan(state=None):
    state = state or load_state()
    if state.get("plan") in ("pro", "team"):
        return state["plan"]
    started = state.get("trial_started")
    days = CONFIG["plans"]["pro"].get("trial_days", 7)
    if started:
        elapsed = (datetime.now(timezone.utc) - datetime.fromisoformat(started)).days
        if elapsed < days:
            return "pro (trial)"
    return "free"


def can_use(feature, state=None):
    plan = effective_plan(state)
    key = plan.split()[0]
    limits = CONFIG["plans"].get(key, {}).get("limits", {})
    if feature == "sync":
        return bool(limits.get("sync"))
    if feature == "unlimited_exports":
        return limits.get("exports_per_day") == -1
    if feature == "team_seats":
        return limits.get("seats", 1) > 1
    return key != "free"


def activate_license(key):
    key = str(key or "").strip().upper()
    prefix = CONFIG["license"]["prefix"]
    if not key.startswith(prefix) or len(key) < len(prefix) + 8:
        return {"ok": False, "message": "Invalid key. Format: " + prefix + "XXXXXXXX"}
    state = load_state()
    state["plan"] = "team" if key.endswith("-TEAM") else "pro"
    state["license_key"] = key
    save_state(state)
    return {"ok": True, "plan": state["plan"]}
