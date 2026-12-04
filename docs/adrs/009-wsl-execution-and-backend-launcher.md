# 009 — WSL Ubuntu Execution First, Behind a BackendLauncher

**Date:** 2026-12-04
**Status:** Accepted, conditional on the Windows–WSL boundary and Distribution gates.

## Decision

1. V1 targets a **Windows desktop with the backend in WSL Ubuntu**. A `BackendLauncher` interface has exactly one implementation in V1, the WSL launcher.
2. Launch with a single non-interactive command, passing arguments separately:

   ```
   wsl.exe -d Ubuntu --exec /home/USER/.px/backend/.venv/bin/python -u -m px_backend
   ```

   Select an explicit distro/user, use absolute executable paths, and **never depend on shell startup files**.
3. Repositories, SQLite, agent credentials and transcripts all live in the same Linux environment. Store the runtime metadata and DB there.
4. Cleanup escalates only against the **owned process tree**. **Never terminate the user's whole WSL distro.**
5. On a crash: mark unfinished runs `interrupted` and reconcile transcript/session anchors before any retry. **Do not automatically resend an ambiguous turn.**

## Distribution

| Stage | Approach |
|---|---|
| Development | `uv lock`/`sync`; Python backend in WSL; native desktop build on Windows |
| Distribution | Windows installer plus a versioned Linux backend provisioned into the selected distro. PyInstaller one-directory is a candidate; test SDK executable and data inclusion |
| Upgrade | Handshake version check, stop backend, install versioned build, back up DB and migrate, preserve transcript location. Report missing runtime/auth clearly |

## Consequences

- Pending tests: cold start, distro selection, encoding, pipe traffic, cancellation, parent crash, orphan agent cleanup (task 00c), frozen build (task 00d).
