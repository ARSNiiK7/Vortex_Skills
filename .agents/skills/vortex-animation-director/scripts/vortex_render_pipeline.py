#!/usr/bin/env python3
"""VORTEX local Blender/FFmpeg/ffprobe pipeline helper (Python standard library only)."""
from __future__ import annotations
import argparse, json, shutil, subprocess, sys
from pathlib import Path

def executable(explicit, name):
    value = explicit or shutil.which(name)
    if not value: raise FileNotFoundError(f"Required executable not found: {name}")
    return str(value)

def blender_expression(output, mode, frame, start, end, fps, width, height):
    out=str(output.resolve())
    if mode=="still":
        path=str((output/"still").resolve())
        action=f"s.frame_set({frame}); s.render.filepath={path!r}; bpy.ops.render.render(write_still=True)"
    else:
        path=str((output/"frame_").resolve())
        action=f"s.frame_start={start}; s.frame_end={end}; s.render.filepath={path!r}; bpy.ops.render.render(animation=True)"
    return ("import bpy; from pathlib import Path; "+f"Path({out!r}).mkdir(parents=True,exist_ok=True); "
            "s=bpy.context.scene; "+f"s.render.resolution_x={width}; s.render.resolution_y={height}; "
            f"s.render.fps={fps}; s.render.image_settings.file_format='PNG'; s.render.use_file_extension=True; "+action)

def blender_command(blender, scene, output, mode, frame=1, start=1, end=120, fps=30, width=1920, height=1080):
    return [blender,"--background",str(scene),"--python-expr",blender_expression(output,mode,frame,start,end,fps,width,height)]

def ffmpeg_command(ffmpeg, frames, output, fps, start_number=1, audio=None, overwrite=False):
    cmd=[ffmpeg,"-hide_banner","-loglevel","warning","-framerate",str(fps),"-start_number",str(start_number),"-i",str((frames/"frame_%04d.png").resolve())]
    if audio: cmd += ["-i",str(audio),"-map","0:v:0","-map","1:a:0?","-shortest"]
    cmd += ["-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart"]
    if audio: cmd += ["-c:a","aac","-b:a","192k"]
    return cmd+["-y" if overwrite else "-n",str(output)]

def validate_probe(data, width=None, height=None):
    streams=data.get("streams") or []
    video=next((s for s in streams if s.get("codec_type")=="video"),None)
    if not video: raise ValueError("No video stream found")
    try: duration=float((data.get("format") or {}).get("duration",0))
    except (TypeError,ValueError): duration=0
    if duration<=0: raise ValueError("Media duration is missing or not positive")
    if width and video.get("width")!=width: raise ValueError(f"Width mismatch: expected {width}, got {video.get('width')}")
    if height and video.get("height")!=height: raise ValueError(f"Height mismatch: expected {height}, got {video.get('height')}")
    return {"duration_seconds":duration,"width":video.get("width"),"height":video.get("height"),
            "video_codec":video.get("codec_name"),"frame_rate":video.get("avg_frame_rate"),
            "audio_present":any(s.get("codec_type")=="audio" for s in streams),
            "container":(data.get("format") or {}).get("format_name")}

def run_logged(command, log):
    log.parent.mkdir(parents=True,exist_ok=True)
    r=subprocess.run(command,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=False)
    log.write_text(r.stdout or "",encoding="utf-8")
    if r.returncode: raise RuntimeError(f"Process exited {r.returncode}; inspect {log}")

def cmd_preflight(a):
    for explicit,name in ((a.blender,"blender"),(a.ffmpeg,"ffmpeg"),(a.ffprobe,"ffprobe")):
        exe=executable(explicit,name); r=subprocess.run([exe,"-version"],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=15)
        if r.returncode: raise RuntimeError(f"{name} version check failed")
        print(f"{name}: {r.stdout.splitlines()[0] if r.stdout else 'available'}")
    return 0

def cmd_render(a):
    scene=a.scene.resolve()
    if not scene.is_file(): raise FileNotFoundError(f"Scene not found: {scene}")
    out=a.output.resolve(); out.mkdir(parents=True,exist_ok=True)
    run_logged(blender_command(executable(a.blender,"blender"),scene,out,a.mode,a.frame,a.start,a.end,a.fps,a.width,a.height),out/"render.log")
    expected=[out/"still.png"] if a.mode=="still" else [out/f"frame_{i:04d}.png" for i in range(a.start,a.end+1)]
    missing=[str(p) for p in expected if not p.is_file() or p.stat().st_size==0]
    if missing: raise RuntimeError("Missing/empty rendered files: "+", ".join(missing[:8]))
    print(f"Verified {len(expected)} image(s): {out}"); return 0

def cmd_assemble(a):
    frames=a.frames.resolve()
    if not frames.is_dir() or not any(frames.glob("frame_*.png")): raise FileNotFoundError(f"No frame_*.png sequence in {frames}")
    out=a.output.resolve(); out.parent.mkdir(parents=True,exist_ok=True)
    if out.exists() and not a.overwrite: raise FileExistsError(f"Output exists; pass --overwrite: {out}")
    audio=a.audio.resolve() if a.audio else None
    if audio and not audio.is_file(): raise FileNotFoundError(f"Audio not found: {audio}")
    run_logged(ffmpeg_command(executable(a.ffmpeg,"ffmpeg"),frames,out,a.fps,a.start_number,audio,a.overwrite),out.with_suffix(out.suffix+".ffmpeg.log"))
    if not out.is_file() or out.stat().st_size==0: raise RuntimeError("FFmpeg output missing or empty")
    print(f"Created non-empty output: {out}"); return 0

def cmd_verify(a):
    media=a.media.resolve()
    if not media.is_file() or media.stat().st_size==0: raise FileNotFoundError(f"Media missing/empty: {media}")
    exe=executable(a.ffprobe,"ffprobe")
    q=[exe,"-v","error","-show_entries","format=duration,format_name:stream=codec_type,codec_name,width,height,avg_frame_rate","-of","json",str(media)]
    r=subprocess.run(q,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if r.returncode: raise RuntimeError(f"ffprobe failed: {r.stderr}")
    print(json.dumps(validate_probe(json.loads(r.stdout),a.width,a.height),indent=2)); return 0

def parser():
    p=argparse.ArgumentParser(description="VORTEX local rendering helper"); s=p.add_subparsers(dest="action",required=True)
    q=s.add_parser("preflight"); q.add_argument("--blender"); q.add_argument("--ffmpeg"); q.add_argument("--ffprobe"); q.set_defaults(run=cmd_preflight)
    q=s.add_parser("render"); q.add_argument("scene",type=Path); q.add_argument("--output",type=Path,required=True); q.add_argument("--mode",choices=("still","animation"),default="animation"); q.add_argument("--frame",type=int,default=1); q.add_argument("--start",type=int,default=1); q.add_argument("--end",type=int,default=120); q.add_argument("--fps",type=int,default=30); q.add_argument("--width",type=int,default=1920); q.add_argument("--height",type=int,default=1080); q.add_argument("--blender"); q.set_defaults(run=cmd_render)
    q=s.add_parser("assemble"); q.add_argument("frames",type=Path); q.add_argument("--output",type=Path,required=True); q.add_argument("--fps",type=int,default=30); q.add_argument("--start-number",type=int,default=1); q.add_argument("--audio",type=Path); q.add_argument("--overwrite",action="store_true"); q.add_argument("--ffmpeg"); q.set_defaults(run=cmd_assemble)
    q=s.add_parser("verify"); q.add_argument("media",type=Path); q.add_argument("--width",type=int); q.add_argument("--height",type=int); q.add_argument("--ffprobe"); q.set_defaults(run=cmd_verify)
    return p

def main():
    a=parser().parse_args()
    try: return a.run(a)
    except (OSError,ValueError,RuntimeError,json.JSONDecodeError,subprocess.TimeoutExpired) as e:
        print(f"VORTEX pipeline error: {e}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
