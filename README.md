# Amethyst Stable AltSource

This repository publishes an AltStore-compatible source JSON for the official Amethyst iOS project.

## Source URL

After the first successful GitHub Actions run, add this URL to LiveContainer:

`https://raw.githubusercontent.com/rithikgoodboi17/Amethyst-stable-source/main/source.json`

## Important status

The upstream project currently documents AltStore/SideStore trusted-source builds as "coming soon", and its GitHub Releases API currently returns no published releases. Therefore this source starts with an empty app list. It will only list Amethyst after the official upstream repository publishes a **non-prerelease GitHub Release containing an IPA asset**.

This project does not build, re-sign, modify, or mirror Amethyst. It only links to official release assets. No nightly builds or Actions artifacts are included.

## Updating

GitHub Actions checks the upstream Releases API every 6 hours and can also be run manually from the Actions tab. When a stable IPA release appears, it updates `source.json`.

The source refreshes in LiveContainer when you refresh its sources; it does not silently install updates in the background.
