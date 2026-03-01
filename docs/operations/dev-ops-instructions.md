# Dev Ops Instructions

## Deployment Model

The current MVP is not deployed as a service. It is run locally as a Python CLI.

## Required Environments

- Python 3.14 or compatible local runtime

## Configuration Overview

- default data root: `var/data`
- alternate data root: pass `--root <path>` to the CLI

## Migration And Rollback References

No schema or deployment migrations exist yet. Rollback is currently handled through git history.

## Operational Responsibilities

The development team is responsible for local execution support, artifact integrity, and future migration to a deployable runtime.
