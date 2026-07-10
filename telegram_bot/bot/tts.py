import subprocess

import edge_tts


async def synthesize_to_ogg(text: str, voice: str, mp3_path: str, ogg_path: str) -> None:
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(mp3_path)
    _convert_to_ogg(mp3_path, ogg_path)


def _convert_to_ogg(mp3_path: str, ogg_path: str) -> None:
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", mp3_path,
            "-ar", "48000", "-ac", "1", "-c:a", "libopus",
            ogg_path,
        ],
        check=True,
    )
