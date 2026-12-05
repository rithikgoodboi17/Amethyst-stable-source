#!/usr/bin/env python3
"""Generate separate stable and nightly AltSource feeds for Amethyst iOS."""
import json
import urllib.request
from datetime import datetime, timezone

UPSTREAM = "https://api.github.com/repos/AngelAuraMC/Amethyst-iOS"
ICON = "https://raw.githubusercontent.com/AngelAuraMC/Amethyst-iOS/main/Natives/Assets.xcassets/AppIcon-Light.appiconset/1024x1024.png"
STABLE_URL = "https://raw.githubusercontent.com/rithikgoodboi17/Amethyst-stable-source/main/source.json"
NIGHTLY_URL = "https://raw.githubusercontent.com/rithikgoodboi17/Amethyst-stable-source/main/nightly.json"

def get_json(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "Amethyst-AltSource"})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")

def main():
    releases = get_json(UPSTREAM + "/releases?per_page=100")
    app = None
    for release in releases:
        if release.get("draft") or release.get("prerelease"):
            continue
        assets = [a for a in release.get("assets", []) if a.get("name", "").lower().endswith(".ipa")]
        if not assets:
            continue
        asset = assets[0]
        version = (release.get("tag_name") or release.get("name") or "").lstrip("v").strip()
        if not version:
            continue
        app = {
            "appID": "org.angelauramc.amethyst",
            "name": "Amethyst",
            "bundleIdentifier": "org.angelauramc.amethyst",
            "developerName": "Amethyst contributors",
            "subtitle": "Minecraft: Java Edition launcher for iOS",
            "localizedDescription": "Official stable release of Amethyst for iOS and iPadOS.",
            "iconURL": ICON,
            "tintColor": "#7B61FF",
            "category": "games",
            "versions": [{
                "version": version,
                "date": release.get("published_at") or datetime.now(timezone.utc).isoformat(),
                "downloadURL": asset["browser_download_url"],
                "size": int(asset.get("size") or 0),
                "versionDescription": release.get("body") or "Official stable release."
            }]
        }
        break

    stable_news = [] if app else [{
        "title": "No official stable IPA published yet",
        "identifier": "dev.rithikgoodboi17.amethyst-stable-status",
        "caption": "The stable feed will list Amethyst here when the upstream project publishes an official non-prerelease IPA release. Test builds are kept in the separate Amethyst Nightly source.",
        "date": datetime.now(timezone.utc).isoformat(),
        "tintColor": "#7B61FF",
        "imageURL": ICON,
        "url": NIGHTLY_URL
    }]
    write_json("source.json", {
        "name": "Amethyst Stable",
        "identifier": "dev.rithikgoodboi17.amethyst-stable-source",
        "sourceURL": STABLE_URL,
        "iconURL": ICON,
        "apps": [app] if app else [],
        "news": stable_news
    })

    runs = get_json(UPSTREAM + "/actions/runs?branch=main&event=push&per_page=20").get("workflow_runs", [])
    news = []
    for run in runs:
        if run.get("status") != "completed" or run.get("conclusion") != "success":
            continue
        artifacts = get_json(UPSTREAM + f"/actions/runs/{run['id']}/artifacts").get("artifacts", [])
        artifact_options = [
            ("org.angelauramc.amethyst-ios.ipa", "Full IPA", "Larger full build"),
            ("org.angelauramc.amethyst.slimmed-ios.ipa", "Slimmed IPA", "Smaller slimmed build")
        ]
        found = []
        for artifact_name, label, description in artifact_options:
            artifact = next((a for a in artifacts if a.get("name") == artifact_name and not a.get("expired")), None)
            if artifact:
                found.append((artifact, label, description))
        if not found:
            continue
        for artifact, label, description in found:
            news.append({
                "title": f"Amethyst Nightly — {label}",
                "identifier": f"dev.rithikgoodboi17.amethyst-nightly-{run['id']}-{label.lower().replace(' ', '-')}",
                "caption": f"{description}. Upstream CI test build, not a stable release. Download the ZIP, extract the IPA in Files, then share the IPA to LiveContainer.",
                "date": run.get("created_at") or datetime.now(timezone.utc).isoformat(),
                "tintColor": "#D97706",
                "imageURL": ICON,
                "url": f"https://nightly.link/AngelAuraMC/Amethyst-iOS/actions/artifacts/{artifact['id']}.zip"
            })
        break
    write_json("nightly.json", {
        "name": "Amethyst Nightly (test builds)",
        "identifier": "dev.rithikgoodboi17.amethyst-nightly-source",
        "sourceURL": NIGHTLY_URL,
        "iconURL": ICON,
        "apps": [],
        "news": news
    })
    print("Stable feed:", "IPA available" if app else "waiting for official stable IPA release")
    print("Nightly feed:", f"{len(news)} build download link(s)" if news else "no active upstream IPA artifact found")

if __name__ == "__main__":
    main()
