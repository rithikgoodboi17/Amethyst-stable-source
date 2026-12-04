#!/usr/bin/env python3
"""Generate an AltStore-compatible source from official Amethyst stable releases."""
import json
import os
import urllib.request
from datetime import datetime, timezone

UPSTREAM = "https://api.github.com/repos/AngelAuraMC/Amethyst-iOS/releases?per_page=100"
OUTPUT = "source.json"
SOURCE_NAME = "Amethyst Stable"
SOURCE_IDENTIFIER = "dev.rithikgoodboi17.amethyst-stable-source"
ICON = "https://raw.githubusercontent.com/AngelAuraMC/Amethyst-iOS/main/fastlane/metadata/en-US/ images/app_icon.png"

def get_json(url):
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Amethyst-Stable-AltSource"
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)

def main():
    releases = get_json(UPSTREAM)
    stable = [r for r in releases if not r.get("draft") and not r.get("prerelease")]
    app = None

    for release in stable:
        ipa_assets = [
            asset for asset in release.get("assets", [])
            if asset.get("name", "").lower().endswith(".ipa")
            and asset.get("browser_download_url")
        ]
        if not ipa_assets:
            continue

        asset = ipa_assets[0]
        version = (release.get("tag_name") or release.get("name") or "").strip().lstrip("v")
        if not version:
            continue
        published = release.get("published_at") or datetime.now(timezone.utc).isoformat()
        size = int(asset.get("size") or 0)
        app = {
            "appID": "dev.crystall1ne.amethyst",
            "name": "Amethyst",
            "bundleIdentifier": "dev.crystall1ne.amethyst",
            "developerName": "Amethyst contributors",
            "subtitle": "Minecraft: Java Edition launcher for iOS",
            "localizedDescription": "Official stable release of Amethyst for iOS and iPadOS. Download is served directly from the official Amethyst GitHub release.",
            "iconURL": "https://raw.githubusercontent.com/AngelAuraMC/Amethyst-iOS/main/fastlane/metadata/en-US/images/app_icon.png",
            "tintColor": "#7B61FF",
            "category": "games",
            "versions": [{
                "version": version,
                "date": published,
                "downloadURL": asset["browser_download_url"],
                "size": size,
                "versionDescription": release.get("body") or "Official stable release."
            }]
        }
        break

    source = {
        "name": SOURCE_NAME,
        "identifier": SOURCE_IDENTIFIER,
        "sourceURL": "https://raw.githubusercontent.com/rithikgoodboi17/Amethyst-stable-source/main/source.json",
        "apps": [app] if app else [],
        "news": []
    }

    with open(OUTPUT, "w", encoding="utf-8") as file:
        json.dump(source, file, indent=2, ensure_ascii=False)
        file.write("\n")

    if app:
        print(f"Published stable Amethyst {app['versions'][0]['version']} in source.json")
    else:
        print("No stable upstream GitHub release with an IPA asset exists yet; source remains valid but empty.")

if __name__ == "__main__":
    main()
