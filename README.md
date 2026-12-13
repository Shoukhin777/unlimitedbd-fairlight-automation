# UnlimitedBD Fairlight Automation

Created and owned by Shoukhin.

Audit explicit timeline audio-track assignments and produce a verified read-only inventory of Resolve audio tracks and their item counts.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use the supplied peak and gain estimates for a conservative mix headroom check. Use --inspect with the vendor scripting module to count audio track items. This is not a Fairlight DSP or mastering engine.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Track roles, intended gain and peak evidence; optional current timeline read-only observation.

Output: Track-role and peak headroom checks; audio item counts from Resolve.

Limitations: No automatic gain changes, loudness normalization, noise removal or voice isolation. Supplied peak data is not measured LUFS. Audio inventory requires an active Resolve timeline. No production audio changes. Separate FFmpeg quality tool measures audio.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Fairlight #DavinciResolve #Audio #Mixing #Automation #Python #OpenSource #UnlimitedbdLabs

## License

MIT. See LICENSE.
