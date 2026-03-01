# Architecture

## Overview

Option B currently uses a single Python package with a service layer and CLI entry point.

## Components

- `option_b.service`: workflow and storage logic
- `option_b.cli`: command-line interface
- `tests/`: unit and acceptance coverage

## Storage

Workspaces are stored under a configurable root directory as JSON and Markdown artifacts.

## Planned Evolution

Future phases add requirement management, validation evidence, export, and certification logic on top of the same workspace model.
