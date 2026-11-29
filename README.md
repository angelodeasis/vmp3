# vmp3

A lightweight command-line tool for converting permitted YouTube audio downloads into MP3 files.

vmp3 provides a simple interactive workflow with optional filename customization, output directory selection, bitrate control, and an 8D-style stereo movement effect.

## Features

- Download audio from a supported YouTube video URL
- Convert audio to MP3
- Choose a custom output filename
- Select your output folder
- Apply an optional 8D-style stereo panning effect
- Choose MP3 bitrate
- Display download progress
- Open the output folder after conversion

## Requirements

- Python 3.10 or newer
- FFmpeg
- pipx (recommended for installation)

## Installation

### 1. Install FFmpeg and pipx

On macOS, using Homebrew:

```bash
brew install ffmpeg pipx
```

Ensure pipx is available in your PATH:

```bash
pipx ensurepath
```

Restart your terminal if necessary.

### 2. Install vmp3

Extract the project files, navigate to the project directory, and run:

```bash
pipx install .
```

Once installed, you can run vmp3 from any directory.

## Usage

### Interactive mode

Start vmp3:

```bash
vmp3
```

The tool will prompt you for:

1. YouTube URL
2. Output folder
3. Custom filename
4. Whether to apply the 8D effect

Leave the filename blank to use the original video title.

### Direct URL mode

You can also provide the URL directly:

```bash
vmp3 "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Custom filename

```bash
vmp3 "URL" --name "My Track"
```

The resulting file will be named:

```text
My Track.mp3
```

### Custom output folder

```bash
vmp3 "URL" --output ~/Music
```

By default, files are saved to:

```text
~/Downloads
```

### 8D audio

Apply the 8D-style stereo movement effect:

```bash
vmp3 "URL" --8d
```

The effect creates a smooth, rotating stereo pan that moves audio between the left and right channels.

**Note:** This is a stereo panning effect, not true binaural recording or immersive spatial audio.

### Bitrate

Choose an MP3 bitrate:

```bash
vmp3 "URL" --bitrate 320
```

Supported bitrates:

- 128 kbps
- 192 kbps (default)
- 256 kbps
- 320 kbps

## Command Options

| Option | Description |
|---|---|
| `--name`, `-n` | Set a custom filename |
| `--output`, `-o` | Set the output directory |
| `--bitrate`, `-b` | Choose MP3 bitrate |
| `--8d` | Apply 8D-style stereo movement |
| `--quiet`, `-q` | Skip interactive prompts |
| `--help` | Display available options |

Example combining options:

```bash
vmp3 "URL" \
  --name "Favorite Track" \
  --output ~/Music \
  --bitrate 320 \
  --8d
```

##