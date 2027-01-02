# Install a private workspace

The owner verifies the source and approved release before installing. Preserve existing workspace files. For upgrade and rollback see [the installer guide](docs/INSTALL_AND_UPGRADE.md). A draft release cannot authorize an install.

1. Confirm the installer source, approved manifest and organization configuration with the owner. Keep credentials in the approved store.
2. In the source checkout, use the approved local manifest and your own configuration. The following paths are placeholders.

```sh
python3 scripts/aios/aios.py install --repo . --release APPROVED_MANIFEST --target ../workspace --config PRIVATE_CONFIG
python3 scripts/aios/aios.py verify --target ../workspace --repo .
```

3. Open the installed folder, read [AGENTS.md](AGENTS.md) and [SETUP.md](SETUP.md), and run the role check there. Stop on a mismatch. Inspect all staged names before committing. Never commit secret files.
4. Verify workspace protections, review access and backups. Obtain authorized Evergreen access separately. Keep method-dependent jobs on hold until connected.
