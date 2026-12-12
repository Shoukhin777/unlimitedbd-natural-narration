# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_count(self):
        self.assertEqual(len(run(E)["segments"]),2)
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(segments=E["segments"]*2))
    def test_pause(self):
        d=copy.deepcopy(E);d["segments"][0]["pause_ms"]=6000;self.assertRaises(ValueError,run,d)
    def test_text(self):
        d=copy.deepcopy(E);d["segments"][0]["text"]="";self.assertRaises(ValueError,run,d)
    def test_empty(self):
        self.assertRaises(ValueError,run,dict(segments=[]))
    def test_mock_wav(self):
        import wave
        from core import synthesize
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);exe=p/"piper";exe.touch();model=p/"voice.onnx";model.touch()
            def emit(args,**kw):
                with wave.open(args[-1],"wb") as w:w.setparams((1,2,16000,0,"NONE","not compressed"));w.writeframes(b"\x00\x00"*160)
            with patch("core.subprocess.run",side_effect=emit):self.assertEqual(len(synthesize(E,exe,model,p/"output")["segments"]),2)
