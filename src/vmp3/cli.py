from pathlib import Path
import shutil
import sys

import typer
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, DownloadColumn, TransferSpeedColumn, TimeRemainingColumn
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.text import Text
from yt_dlp import YoutubeDL

app = typer.Typer(add_completion=False, help="Download permitted audio as MP3.")
console = Console()


def progress_hook(progress: Progress, task_id):
    def hook(data):
        status = data.get("status")
        if status == "downloading":
            total = data.get("total_bytes") or data.get("total_bytes_estimate")
            downloaded = data.get("downloaded_bytes", 0)
            if total:
                progress.update(task_id, total=total, completed=downloaded)
            else:
                progress.update(task_id, completed=downloaded)
        elif status == "finished":
            progress.update(task_id, completed=progress.tasks[task_id].total or 1,
                           total=progress.tasks[task_id].total or 1,
                           description="Converting audio…")
    return hook


def run_download(url: str, output_dir: Path, bitrate: str, quiet: bool):
    output_dir.expanduser().mkdir(parents=True, exist_ok=True)
    output_template = str(output_dir.expanduser() / "%(title).180B [%(id)s].%(ext)s")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        console.print("[red]FFmpeg wasn't found.[/red] Install it with: [bold]brew install ffmpeg[/bold]")
        raise typer.Exit(1)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        DownloadColumn(),
        TransferSpeedColumn(),
        TimeRemainingColumn(),
        console=console,
        transient=False,
    ) as progress:
        task_id = progress.add_task("Downloading audio…", total=None)
        opts = {
            "format": "bestaudio/best",
            "outtmpl": output_template,
            "noplaylist": True,
            "ignoreerrors": False,
            "quiet": True,
            "no_warnings": True,
            "overwrites": False,
            "continuedl": True,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": bitrate,
            }],
            "progress_hooks": [progress_hook(progress, task_id)],
        }
        try:
            with YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=True)
                if not info:
                    raise RuntimeError("No media information was returned.")
                if "entries" in info:
                    raise RuntimeError("Playlists are disabled; please paste a single video URL.")
                filename = Path(ydl.prepare_filename(info)).with_suffix(".mp3")
        except Exception as exc:
            console.print(f"\n[red]Download failed:[/red] {exc}")
            raise typer.Exit(1)

    if not filename.exists():
        # Some postprocessor/version combinations may use a slightly different output path.
        candidates = sorted(output_dir.expanduser().glob(f"*[{info.get('id', '')}].mp3"))
        if candidates:
            filename = candidates[-1]
    console.print(Panel.fit(
        f"[bold green]Done![/bold green]\n[white]{filename}[/white]",
        title="vmp3",
        border_style="green",
    ))
    if not quiet and sys.platform == "darwin":
        if Confirm.ask("Open the output folder?", default=False):
            import subprocess
            subprocess.run(["open", str(filename.parent)], check=False)


@app.command()
def main(
    url: str = typer.Argument(None, help="YouTube video URL (omit to be prompted)."),
    output: Path = typer.Option(Path.home() / "Downloads", "--output", "-o", help="Output directory."),
    bitrate: str = typer.Option("192", "--bitrate", "-b", help="MP3 bitrate: 128, 192, 256, or 320."),
    quiet: bool = typer.Option(False, "--quiet", "-q", help="Skip the optional folder-opening prompt."),
):
    """Convert a permitted YouTube audio source to an MP3 file."""
    if bitrate not in {"128", "192", "256", "320"}:
        console.print("[red]Bitrate must be 128, 192, 256, or 320.[/red]")
        raise typer.Exit(2)
    console.print(Panel.fit("[bold cyan]vmp3[/bold cyan]  [dim]YouTube audio → MP3[/dim]", border_style="cyan"))
    if not url:
        url = Prompt.ask("Paste a YouTube URL").strip()
    if not url.startswith(("https://", "http://")):
        console.print("[red]Please enter a valid http(s) URL.[/red]")
        raise typer.Exit(2)
    run_download(url, output, bitrate, quiet)


if __name__ == "__main__":
    app()
