<!-- Generated from private documentation source. Do not edit directly. Source SHA256: 2a4f577aedfec59ca4e7671db754bceeaf4b7b317b6403ec969585410b2cce58 -->

# gdam Actions

GitHub Actions for installing gdam and publishing verified addon releases. Pin action references to a reviewed full commit SHA.

Use `install` with an exact `version` and reviewed `archive-sha256`. Use `publish` to register an existing immutable GitHub Release, or `release` to create one from verified ZIP bytes. Publishing requires `contents: read` and `id-token: write`; the release action also requires `contents: write`.

For development, run `mise run setup` and `mise run check`. CI exercises real Linux and macOS installations and rejects publication requests that lack the required release or authority.

## Contributor verification

Mise locks the tool versions, and Akros checks the composite actions’ workflow configuration.

```sh
mise run setup
mise run check
```

`mise run build` records the identified composite action sources in `.artifacts/build/action-sources.json`. The complete gate checks that those sources match after validation. Existing product release rules and artifacts remain owned by this repository. End users install the product’s published distribution.

## Contributor task interface

Contributor tool versions and task entry points live in the native Mise configuration. Use `mise run lint` for source checks, `mise run test` for the applicable behavioral tests, and `mise run check` for the complete supported gate. `mise run clean` removes declared generated outputs while preserving source, credentials and retained data. This package has no application development service.
