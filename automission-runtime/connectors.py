import importlib
import os

ALLOWED_ADAPTERS = tuple(x.strip() for x in os.getenv("AUTOMISSION_ADAPTER_ALLOWLIST", "").split(",") if x.strip())

CHANNELS = ("employment","freelancing","ai_marketing","digital_store","yatharth_ai_music","economic_vision")

def module_for(channel):
    canonical = str(channel or "").strip().replace("-", "_")
    if canonical not in CHANNELS:
        raise ValueError("unsupported channel")
    return os.getenv("AUTOMISSION_" + canonical.upper() + "_ADAPTER", "").strip()

def load(channel):
    name = module_for(channel)
    if not name:
        return None
    if ALLOWED_ADAPTERS and name not in ALLOWED_ADAPTERS:
        raise RuntimeError("adapter is not allowlisted: " + name)
    if not (name.startswith("adapters.") or (ALLOWED_ADAPTERS and name in ALLOWED_ADAPTERS)):
        raise RuntimeError("adapter must use the adapters namespace")
    module = importlib.import_module(name)
    for fn in ("health","discover","prepare","execute"):
        if not callable(getattr(module, fn, None)):
            raise RuntimeError("adapter " + name + " missing " + fn)
    return module

def health_all():
    result = {}
    for channel in CHANNELS:
        try:
            adapter = load(channel)
            result[channel] = "READY" if adapter and bool(adapter.health()) else "NOT_READY"
        except Exception as exc:
            result[channel] = "ERROR:" + str(exc)
    return result

def discover_all():
    """Collect adapter candidates without treating source URLs as verified evidence.

    Every candidate remains subject to the normal preparation and human-review gates.
    """
    items = []
    status = {}
    for channel in CHANNELS:
        try:
            adapter = load(channel)
            if adapter is None:
                status[channel] = "NOT_CONFIGURED"
                continue
            if not adapter.health():
                status[channel] = "NOT_READY"
                continue
            records = adapter.discover()
            if not isinstance(records, list):
                raise TypeError("adapter discover() must return a list")
            accepted = 0
            for record in records:
                if not isinstance(record, dict):
                    continue
                candidate = dict(record)
                candidate["channel"] = channel
                candidate.setdefault("source", "adapter:" + module_for(channel))
                if not candidate.get("evidence_url") and candidate.get("url"):
                    candidate["evidence_url"] = candidate["url"]
                items.append(candidate)
                accepted += 1
            status[channel] = "CANDIDATES_FOUND" if accepted else "READY_EMPTY"
        except Exception as exc:
            status[channel] = "ERROR:" + str(exc)
    return {"items": items, "status": status}
