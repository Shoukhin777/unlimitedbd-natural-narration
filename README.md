# UnlimitedBD Natural Narration

Created and owned by Shoukhin.

Prepare bounded narration segments and optionally synthesize local WAV speech using an operator-installed Piper executable and licensed voice model.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the example for a narration plan. To synthesize use python tool.py example.json --piper PIPER_EXECUTABLE --model VOICE_ONNX --output NEW_DIRECTORY. Voice and runtime must be installed independently. The pause metadata is intended for a downstream audio assembler.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Text segments and pauses, plus optional trusted Piper executable and voice model.

Output: Speech plan or synthesized WAV segments with verified PCM format and lengths.

Limitations: Voice quality depends on the selected model. No voice cloning, model downloads or claim of human indistinguishability. Piper and model licenses are separate. Synthesis requires local installation.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Tts #Narration #Piper #Audio #Voiceover #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
