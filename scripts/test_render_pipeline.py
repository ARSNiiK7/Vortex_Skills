import importlib.util, unittest
from pathlib import Path
SCRIPT=Path(__file__).resolve().parents[1]/"skills/vortex-animation-director/scripts/vortex_render_pipeline.py"
SPEC=importlib.util.spec_from_file_location("vortex_pipeline",SCRIPT)
PIPE=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(PIPE)
class PipelineTests(unittest.TestCase):
 def test_blender_command_uses_background_and_scene_path(self):
  c=PIPE.blender_command("blender",Path("my scene.blend"),Path("out"),"animation",end=24)
  self.assertEqual(c[:3],["blender","--background","my scene.blend"]); self.assertIn("s.frame_end=24",c[-1])
 def test_still_mode_uses_single_frame(self):
  e=PIPE.blender_expression(Path("out"),"still",7,1,10,30,800,600)
  self.assertIn("s.frame_set(7)",e); self.assertIn("write_still=True",e)
 def test_ffmpeg_sequence_and_no_overwrite(self):
  c=PIPE.ffmpeg_command("ffmpeg",Path("frames"),Path("final.mp4"),30)
  self.assertTrue(any(x.endswith("frame_%04d.png") for x in c)); self.assertIn("-n",c); self.assertNotIn("-y",c)
 def test_optional_audio_is_mapped(self):
  c=PIPE.ffmpeg_command("ffmpeg",Path("frames"),Path("final.mp4"),30,audio=Path("voice track.wav"))
  self.assertIn("voice track.wav",c); self.assertIn("1:a:0?",c); self.assertIn("-shortest",c)
 def test_probe_rejects_missing_video_and_wrong_dimensions(self):
  with self.assertRaises(ValueError): PIPE.validate_probe({"streams":[],"format":{"duration":"2"}})
  d={"streams":[{"codec_type":"video","width":1920,"height":1080}],"format":{"duration":"4.5"}}
  with self.assertRaises(ValueError): PIPE.validate_probe(d,1280,720)
 def test_probe_reports_audio_and_codec(self):
  d={"streams":[{"codec_type":"video","codec_name":"h264","width":1920,"height":1080,"avg_frame_rate":"30/1"},{"codec_type":"audio"}],"format":{"duration":"12.5"}}
  r=PIPE.validate_probe(d,1920,1080); self.assertEqual(r["duration_seconds"],12.5); self.assertTrue(r["audio_present"])
if __name__=="__main__": unittest.main()
