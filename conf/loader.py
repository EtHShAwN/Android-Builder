# conf/loader.py
from pathlib import Path
from utils.log import journal

def _parse_(f,name):
    res = {}
    val = []
    while True:
        pos = f.tell()
        line = f.readline()

        if not line:
            break

        stripped = line.strip()

        # Stop when next section begins
        if stripped.startswith("[") and stripped.endswith("]"):
            f.seek(pos)
            break

        # Skip empty or comment lines
        if "=" not in stripped:
            continue

        key, value = stripped.split("=", 1)
        key = key.strip()
        value = value.strip()
        val.append({key:value})
        journal("debug", f"[loader._parse_]:{key},{value}")
    res[name]=val
    return res

def load():
    chunks = {}

    with Path("conf.toml").open("r", encoding="utf-8") as f:
        while True:
            line = f.readline()

            if not line:
                break

            stripped = line.strip()

            if stripped.startswith("[") and stripped.endswith("]"):
                name = stripped[1:-1].strip()
                journal("debug", f"Chunk {name} found")
                if name.lower() == "tools":
                    journal("debug","parsing tools chunk")
                    parsed = _parse_(f,"tools")
                    chunks.update(parsed)
                elif name.lower() == "build":
                    journal("debug","parsing build chunk")
                    parsed = _parse_(f,"build")
                    chunks.update(parsed)
                elif name.lower() == "android":
                    journal("debug","parsing android chunk")
                    parsed = _parse_(f,"android")
                    chunks.update(parsed)
                else:
                    journal("error",f"Invalid section {name}")

    return chunks
