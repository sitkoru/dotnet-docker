import json
import re
import sys
from pathlib import Path


def build_matrix(config, releases):
    versions = config["versions"]
    if config["default"] not in versions or len(set(versions)) != len(versions):
        raise ValueError("Нужны уникальные версии и одна из них по умолчанию")
    rows = []
    for major in versions:
        channel = f"{major}.0"
        release, = [r for r in releases if r["channel-version"] == channel]
        runtime = release["latest-runtime"]
        sdk = release["latest-sdk"]
        if not all(re.fullmatch(rf"{major}\.0\.[0-9]+", v) for v in (runtime, sdk)):
            raise ValueError(f"Ожидались стабильные версии {channel}, получены {runtime} и {sdk}")
        tags = [runtime, channel, str(major)]
        if major == config["default"]:
            tags.append("latest")
        rows.append({
            "runtime": runtime,
            "sdk": sdk,
            "base": " ".join(tags),
            "chrome": " ".join(tag + "-chrome-deps" for tag in tags),
        })
    return rows


if __name__ == "__main__":
    config = json.loads(Path("versions.json").read_text())
    rows = build_matrix(config, json.load(sys.stdin)["releases-index"])
    print(json.dumps({"include": rows}))
