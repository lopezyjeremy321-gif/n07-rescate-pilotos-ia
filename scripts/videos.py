"""Tres videos de ~30 s sin voz (texto en pantalla en inglés, con subtítulos EN y ES aparte) que explican cada servicio.
El guion es GUIONES (igual que negocio/GUIONES-VIDEO.md; un test comprueba que coinciden).
Uso: python scripts/videos.py → web/videos/{diagnostico,endurecimiento,mantenimiento}.mp4, .jpg y -en/-es.vtt (necesita ffmpeg)"""
from __future__ import annotations

import shutil
import subprocess
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT_SERIF = "C\\:/Windows/Fonts/georgiai.ttf"
FONT = "C\\:/Windows/Fonts/segoeui.ttf"
FONDO, COBRE, TEXTO = "0x1c1712", "0xf2a46b", "0xf6f1e9"
DUR = [7, 8, 8, 7]

GUIONES = {
    "diagnostico": [("Your AI pilot worked in the demo. Now it doesn't.", "Su piloto de IA funcionaba en la demo. Ahora no."),
                    ("One week, read-only: architecture, costs, quality, risks.", "Una semana, en solo lectura: arquitectura, costos, calidad y riesgos."),
                    ("A score for 8 production basics, and a plan with effort and savings.", "Una puntuación de 8 básicos de producción y un plan con esfuerzo y ahorro."),
                    ("Fixed price: US$750. Yours, even if you stop there.", "Precio fijo: US$750. Es suyo aunque se quede ahí.")],
    "endurecimiento": [("Hardening, in phases you sign off one by one.", "Endurecimiento, en fases que usted aprueba una a una."),
                       ("An evaluation set that must pass before every deploy.", "Un conjunto de evaluación que debe pasar antes de cada despliegue."),
                       ("A person approves every action. Every answer leaves a trace.", "Una persona aprueba cada acción. Cada respuesta deja una traza."),
                       ("Cost caps, guardrails and the EU AI notice.", "Topes de costo, barreras de seguridad y el aviso de IA de la UE.")],
    "mantenimiento": [("Models change. Prompts change. Quality drifts.", "Los modelos cambian. Los prompts cambian. La calidad se mueve."),
                      ("Every month: run the evaluation set and compare.", "Cada mes: pasar el conjunto de evaluación y comparar."),
                      ("Review costs and traces. Update the guardrails.", "Revisar costos y trazas. Ajustar las barreras."),
                      ("From US$500 a month. Written report every month.", "Desde US$500 al mes. Informe escrito cada mes.")],
}


def ts(s: float) -> str:
    return f"00:{int(s // 60):02d}:{s % 60:06.3f}"


def vtt(lineas: list[str]) -> str:
    t, partes = 0.0, ["WEBVTT", ""]
    for i, (texto, d) in enumerate(zip(lineas, DUR)):
        partes += [str(i + 1), f"{ts(t)} --> {ts(t + d - 0.3)}", texto, ""]
        t += d
    return "\n".join(partes)


def video(nombre: str, planos: list[tuple[str, str]], tmp: Path, dest: Path):
    piezas = []
    for i, ((en, _), d) in enumerate(zip(planos, DUR)):
        (tmp / f"t{i}.txt").write_text("\n".join(textwrap.wrap(en, 36)), encoding="utf-8")   # 2 líneas como máximo a 46 px
        (tmp / f"n{i}.txt").write_text(f"{i + 1} / {len(planos)}", encoding="utf-8")
        out = tmp / f"p{i}.mp4"
        vf = (f"drawbox=x=90:y=300:w=8:h=120:color={COBRE}:t=fill,"
              f"drawtext=fontfile='{FONT_SERIF}':textfile=t{i}.txt:fontcolor={TEXTO}:fontsize=46:x=120:y=(h-th)/2:line_spacing=-22,"
              f"drawtext=fontfile='{FONT}':textfile=n{i}.txt:fontcolor={COBRE}:fontsize=24:x=120:y=h-90,"
              f"fade=in:0:10,fade=out:st={d - 0.4}:d=0.4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c={FONDO}:s=1280x720:r=25:d={d}", "-vf", vf,
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", out.name], cwd=tmp, check=True)
        piezas.append(out)
    (tmp / "lista.txt").write_text("".join(f"file '{p.name}'\n" for p in piezas), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-c:v", "libx264", "-crf", "28", "-preset", "slow",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dest / f"{nombre}.mp4")], cwd=tmp, check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "3", "-i", str(dest / f"{nombre}.mp4"), "-frames:v", "1", "-q:v", "4", str(dest / f"{nombre}.jpg")], check=True)
    (dest / f"{nombre}-en.vtt").write_text(vtt([en for en, _ in planos]), encoding="utf-8")
    (dest / f"{nombre}-es.vtt").write_text(vtt([es for _, es in planos]), encoding="utf-8")


def main():
    dest = ROOT / "web" / "videos"
    dest.mkdir(parents=True, exist_ok=True)
    for nombre, planos in GUIONES.items():
        tmp = ROOT / "verificacion" / f"_video_{nombre}"
        tmp.mkdir(parents=True, exist_ok=True)
        video(nombre, planos, tmp, dest)
        shutil.rmtree(tmp, ignore_errors=True)
        print(nombre, f"{(dest / f'{nombre}.mp4').stat().st_size / 1e3:.0f} KB", sum(DUR), "s")


if __name__ == "__main__":
    main()
