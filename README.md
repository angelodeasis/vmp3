# vmp3

A small, polished command-line utility that saves audio from YouTube as an MP3. Use only for content you own, have permission to download, or are otherwise legally permitted to access. Respect YouTube's terms and applicable copyright law; vmp3 does not bypass DRM or access controls.

## Requirements

- Python 3.10+
- FFmpeg

On macOS, install FFmpeg with Homebrew:

```bash
brew install ffmpeg
```

## Install once

From the project directory, install it into an isolated command-line environment with `pipx`:

```bash
brew install pipx
pipx ensurepath
pipx install .
```

Restart your terminal if `pipx ensurepath` says your PATH needs updating.

## Use

Interactive prompt:

```bash
vmp3
```

Direct URL:

```bash
vmp3 "https://www.youtube.com/watch?v=VIDEO_ID"
```

Options:

```bash
vmp3 --bitrate 320 "URL"
vmp3 --output ~/Music "URL"
vmp3 --quiet "URL"
vmp3 --help
```

MP3s are saved to `~/Downloads` by default. Supported bitrates: 128, 192, 256, and 320 kbps.

## Uninstall

```bash
pipx uninstall vmp3
```
