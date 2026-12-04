# Amethyst AltSources

This repository keeps **stable** and **nightly** Amethyst links separate.

## Stable source (recommended)
`https://raw.githubusercontent.com/rithikgoodboi17/Amethyst-stable-source/main/source.json`

Stable feed only lists an app after the official Amethyst project publishes a non-prerelease GitHub Release with an IPA asset.

## Nightly source (testing only)
`https://raw.githubusercontent.com/rithikgoodboi17/Amethyst-stable-source/main/nightly.json`

The nightly feed links to the latest successful upstream CI IPA artifact. GitHub Actions artifacts are ZIP archives and expire. Download the ZIP, extract it in the iPad Files app, then share the extracted IPA to LiveContainer. This is a download notice, not a one-tap installable IPA entry.

## Direct nightly download
[Open upstream Amethyst Actions](https://github.com/AngelAuraMC/Amethyst-iOS/actions) and choose the latest successful **Development build** on `main`. Download the artifact named `org.angelauramc.amethyst-ios.ipa`.

## Logo
Both feeds use the official Amethyst app icon from the upstream source repository.

## Automation
The workflow checks every six hours and can also be run manually. It does not build, re-sign, or modify Amethyst. It only links official upstream release assets and CI artifacts. Nightly builds may contain bugs; use the stable feed when an official stable IPA is published.

Refreshing a source checks its listing; it does not silently install app updates in the background.
