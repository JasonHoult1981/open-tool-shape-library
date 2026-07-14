# Open Tool Shape Library

A community-maintained library of dimensionally accurate 2D tool outlines for CAD layouts, 3D-printed organizers, foam inserts, CNC projects, and laser-cut templates.

## Repository layout

```text
brands/
  manufacturer/
    model-number/
      outline.svg
      metadata.json
      reference.jpg   # optional, contributor-created
```

Start from [`brands/_template`](brands/_template).

## Contributing

1. Fork this repository.
2. Copy `brands/_template` to `brands/manufacturer/model-number`.
3. Replace the sample SVG and metadata.
4. Run `python3 scripts/validate_library.py`.
5. Open a pull request.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licensing

- Tool outlines, measurements, metadata, and contributor-created documentation: [CC0 1.0](LICENSE-DATA)
- Scripts and automation: [MIT](LICENSE-CODE)

Brand and product names remain trademarks of their owners and are used only for identification and compatibility.

## Accuracy warning

Verify community-contributed geometry before manufacturing. Tool revisions and regional variants may differ.
