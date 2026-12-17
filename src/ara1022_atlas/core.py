
"""Neighborhood AQI atlas core (stdlib only)."""
DEMO = {"neighborhoods": [
    {"name": "Old Town", "x": 0, "y": 0, "aqi": 88, "source": "traffic"},
    {"name": "Riverside", "x": 1, "y": 0, "aqi": 54, "source": "river breeze"},
    {"name": "Industrial Park", "x": 2, "y": 0, "aqi": 161, "source": "industry"},
    {"name": "University", "x": 0, "y": 1, "aqi": 67, "source": "traffic"},
    {"name": "Market", "x": 1, "y": 1, "aqi": 112, "source": "delivery trucks"},
    {"name": "Botanical", "x": 2, "y": 1, "aqi": 39, "source": "green cover"},
    {"name": "Airport Rd", "x": 0, "y": 2, "aqi": 143, "source": "aviation + traffic"},
    {"name": "Suburb North", "x": 1, "y": 2, "aqi": 48, "source": "residential"},
    {"name": "Portside", "x": 2, "y": 2, "aqi": 128, "source": "port dust"},
]}

def category(aqi):
    if aqi <= 50: return "Good"
    if aqi <= 100: return "Moderate"
    if aqi <= 150: return "Unhealthy for sensitive groups"
    if aqi <= 200: return "Unhealthy"
    if aqi <= 300: return "Very unhealthy"
    return "Hazardous"

def atlas(data):
    rows = data.get("neighborhoods") if isinstance(data, dict) else None
    if not rows:
        raise ValueError("neighborhoods must not be empty")
    out = []
    for r in rows:
        aqi = float(r["aqi"])
        if not (0 <= aqi <= 500) or not str(r.get("name", "")).strip():
            raise ValueError(f"invalid neighborhood {r!r}")
        out.append({"name": str(r["name"]), "x": int(r.get("x", 0)), "y": int(r.get("y", 0)),
                    "aqi": int(round(aqi)), "category": category(aqi),
                    "source": str(r.get("source", "unknown"))})
    out.sort(key=lambda r: (r["y"], r["x"], r["name"]))
    avg = round(sum(r["aqi"] for r in out) / len(out), 1)
    hot = [r["name"] for r in sorted(out, key=lambda r: -r["aqi"]) if r["aqi"] >= 101]
    cleanest = min(out, key=lambda r: r["aqi"])["name"]
    return {"date": "2026-12-17", "neighborhoods": out, "average_aqi": avg,
            "hotspots": hot, "cleanest": cleanest, "count": len(out)}

def grafico_svg():
    rep = atlas(DEMO)
    rows = []
    for i, r in enumerate(sorted(rep["neighborhoods"], key=lambda x: -x["aqi"])[:5]):
        y = 90 + i * 60
        w = min(560, r["aqi"] * 560 // 200)
        rows.append(f'<text x="40" y="{y}" font-size="17" fill="#a9b7c9">{r["name"]}</text>'
                    f'<rect x="40" y="{y+10}" width="560" height="22" rx="11" fill="#ffffff22"/>'
                    f'<rect x="40" y="{y+10}" width="{w}" height="22" rx="11" fill="#c4b5fd"/>'
                    f'<text x="620" y="{y+28}" font-size="22" font-weight="bold" fill="#c4b5fd">{r["aqi"]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" font-family="sans-serif">\n'
            '<rect width="800" height="420" fill="#070b14"/>'
            '<text x="40" y="48" font-size="26" font-weight="bold" fill="#e8eef7">ARA 1022 — top AQI neighborhoods</text>\n'
            + "\n".join(rows) + "\n</svg>\n")
