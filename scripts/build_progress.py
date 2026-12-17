"""Build docs/progress.json from profile.json and the front matter of labs/*/README.md."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TACTICS = ["reconnaissance", "initial-access", "execution", "persistence",
           "privilege-escalation", "defense-evasion", "credential-access", "discovery",
           "lateral-movement", "collection", "command-and-control", "exfiltration"]
YES = {"yes", "true", "y", "1", "done"}


def front_matter(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip()
    return out


def main():
    profile = json.loads((ROOT / "profile.json").read_text())
    labs = []
    for f in sorted((ROOT / "labs").glob("*/README.md")):
        if f.parent.name.startswith("_"):
            continue
        fm = front_matter(f.read_text(encoding="utf-8"))
        labs.append({
            "folder": f.parent.name,
            "title": fm.get("title", f.parent.name),
            "date": fm.get("date", ""),
            "technique": fm.get("technique", ""),
            "tactic": fm.get("tactic", "").lower(),
            "attacked": fm.get("attacked", "").lower() in YES,
            "detected": fm.get("detected", "").lower() in YES,
            "hardened": fm.get("hardened", "").lower() in YES,
            "stages": [s.strip() for s in fm.get("stages", "").split(",") if s.strip()],
            "verify": fm.get("verify", ""),
        })
    tactics = []
    for t in TACTICS:
        mine = [l for l in labs if l["tactic"] == t]
        tactics.append({"id": t, "name": t.replace("-", " ").capitalize(),
                        "red": any(l["attacked"] for l in mine),
                        "blue": any(l["detected"] for l in mine)})
    stages = {}
    for side, items in profile["stages"].items():
        stages[side] = [dict(s, done=sum(1 for l in labs if s["id"] in l["stages"])) for s in items]
    out = {"profile": {k: v for k, v in profile.items() if k != "stages"},
           "tactics": tactics, "stages": stages,
           "labs": sorted(labs, key=lambda l: l["date"], reverse=True)}
    (ROOT / "docs" / "progress.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"{len(labs)} labs, {sum(t['red'] for t in tactics)} red, {sum(t['blue'] for t in tactics)} blue tactics")


if __name__ == "__main__":
    main()
