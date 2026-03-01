# Architecture

## Overview

Option B currently uses a single Python package with a service layer and CLI entry point.

## Components

- `option_b.service`: workflow and storage logic
- `option_b.cli`: command-line interface
- `web/index.html`: local browser workflow UI
- `tests/`: unit and acceptance coverage

## Storage

Workspaces are stored under a configurable root directory as JSON and Markdown artifacts.

## Planned Evolution

Future work should unify the browser UI with the filesystem-backed CLI state instead of keeping them parallel.
