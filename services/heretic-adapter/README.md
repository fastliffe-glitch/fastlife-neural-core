# Heretic adapter — preflight implemented; worker pending

This directory contains a dependency-free preflight adapter. It checks whether the Heretic CLI is installed and responds to --help.

## Current behavior

    python -m pip install -e services/heretic-adapter
    fastlife-heretic probe --json

The probe locates the heretic executable, invokes only heretic --help without a shell, applies a timeout, and reports available, not_installed, timed_out or help_failed.

It does not load model weights, download datasets, access a GPU, transform a model, upload artifacts, or claim a worker is ready.

## Why this boundary is deliberate

The pinned upstream exposes an interactive CLI (heretic = heretic.main:main), not a stable worker API. Its README says the default configuration performs refusal suppression. The default configuration also includes external datasets and an optional interactive Python shell setting. FASTLIFE will not launch that default workflow unattended.

A real worker still needs a reviewed explicit transformation profile, isolated execution with CPU/RAM/VRAM/time/storage limits, network and dataset policy, artifact hashing and provenance, before/after evaluation and human approval, and an integration test on a small permitted model.

No Heretic model job is executable through this adapter yet. This is an honest preflight milestone, not a completed model-transformation pipeline.
