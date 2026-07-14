# Contributing

Submit only geometry, measurements, photographs, and documentation that you created or have permission to redistribute.

Do not upload manufacturer CAD files, catalog drawings, marketing images, or third-party models unless their license explicitly permits redistribution under CC0.

## Required files

```text
brands/manufacturer/model-number/
  outline.svg
  metadata.json
```

## Trace standard

1. Place the tool flat in its normal storage position.
2. Record adjustable-tool position in metadata.
3. Prefer a flatbed scanner; otherwise photograph directly overhead.
4. Include a reliable measurement reference.
5. Trace the physical profile, not its shadow.
6. Use millimeters and true scale.
7. Keep clearance out of the master outline; record it separately.
8. Check overall dimensions physically.

## SVG rules

- `width` and `height` must use `mm`.
- `viewBox` must match those dimensions.
- Use vector paths or basic vector shapes.
- Do not embed raster images or proprietary fonts.

## Naming

Use lowercase folders and hyphens, for example:

```text
brands/knipex/86-03-250/
```
