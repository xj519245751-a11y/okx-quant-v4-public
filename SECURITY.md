# Security Policy

## Scope

This repository contains public-market-data scanners. The included scanner entry points are intended not to place orders and do not require exchange account credentials.

## Reporting a vulnerability

Please do not publish credentials, private account data, or exploitable details in a public issue. Contact the repository maintainer privately through GitHub's security reporting feature when available.

## Credential hygiene

Never commit API keys, notification tokens, passwords, private settings, or .env files. If a secret is exposed, revoke or rotate it immediately; deleting it from the latest commit alone may not remove it from Git history.
