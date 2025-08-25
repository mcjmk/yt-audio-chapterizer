from pathlib import Path

import click
import whisper


@click.command()
@click.argument("video_path", type=click.Path(exists=True))
@click.option("--model", default="base", help="Whisper model size")
@click.option("--device", default="cpu", help="Device to use for transcription")
@click.option("--output", default="transcript.txt", help="Output file name")
def transcribe(video_path, model, device, output):
    """Transcribe a video file using Whisper."""

    click.echo(f"Transcribing with Whisper {model}...")
    click.echo("This might take a while depending on video length...")

    whisper_model = whisper.load_model(model, device=device)

    result = whisper_model.transcribe(
        video_path,
        verbose=True,
        fp16=device == "cuda",
    )

    transcript_path = Path(output)
    with open(transcript_path, "w") as f:
        f.write(result["text"])

    click.echo(f"Saved to: {transcript_path}")


if __name__ == "__main__":
    transcribe()
