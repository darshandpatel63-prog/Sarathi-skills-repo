import json,subprocess,sys,tempfile,unittest,wave
from pathlib import Path
S=Path(__file__).resolve().parents[1]/'skills/motion-graphics/scripts'
class T(unittest.TestCase):
    def test_render_and_sound(self):
        with tempfile.TemporaryDirectory() as d:
            spec={'size':[320,240],'fps':10,'scenes':[{'type':k,'text':'Hi there','data':[['a',1]],'value':5,'seconds':.5} for k in ('title','lower_third','kinetic','bars','counter')]}
            Path(d,'s.json').write_text(json.dumps(spec))
            subprocess.run([sys.executable,str(S/'motion.py'),str(Path(d,'s.json')),str(Path(d,'o.mp4'))],check=True,capture_output=True)
            self.assertGreater(Path(d,'o.mp4').stat().st_size,1000)
            for k in ('whoosh','pop','ding','riser','hit'):
                subprocess.run([sys.executable,str(S/'sfx.py'),k,str(Path(d,'x.wav'))],check=True)
                with wave.open(str(Path(d,'x.wav'))) as w: self.assertGreater(w.getnframes(),1000)
class C(unittest.TestCase):
    def test_cinematic_has_video_and_audio(self):
        with tempfile.TemporaryDirectory() as d:
            spec=json.loads((S/'cinematic-demo.json').read_text())
            for x in spec['scenes']: x['seconds']=.6
            Path(d,'s.json').write_text(json.dumps(spec))
            subprocess.run([sys.executable,str(S/'cinematic.py'),str(Path(d,'s.json')),str(Path(d,'o.mp4')),'--scale','0.2'],check=True,capture_output=True)
            out=subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type','-of','csv=p=0',str(Path(d,'o.mp4'))],text=True)
            self.assertIn('video',out); self.assertIn('audio',out)
if __name__=='__main__': unittest.main()
