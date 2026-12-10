"""Run a Digital Worker task step in a remote Floo sandbox, then terminate it.

This is the remote counterpart to ``apply_and_release``: instead of leasing a
sandbox that Sico already manages (the Linux workstation or emulator types),
it creates an isolated Floo sandbox on demand, writes a task file into it,
executes it, and tears the sandbox down. Use it when a worker step needs
code execution but no local workstation sandbox is available.

Unlike the other examples, this one needs one third-party package, the Floo
sandbox SDK::

    pip install floo-sandbox

Set ``FLOO_KEY`` (or ``FLOO_API_KEY``) to a Floo API key before running.
For a personal key, also set ``FLOO_ORG_ID`` to the org to act in.
"""

from __future__ import annotations

import os
import sys


TASK_SOURCE = '''\
"""Stand-in for a Digital Worker task step."""

print("hello from a Floo sandbox")
'''


def main() -> int:
    api_key = os.environ.get("FLOO_API_KEY") or os.environ.get("FLOO_KEY", "")
    if not api_key.strip():
        print("Set FLOO_KEY (or FLOO_API_KEY) before running this example.")
        return 2
    # The SDK reads FLOO_API_KEY; accept the shorter name used elsewhere.
    os.environ["FLOO_API_KEY"] = api_key

    try:
        import floo_sandbox
    except ImportError:
        print("Install the Floo sandbox SDK first: pip install floo-sandbox")
        return 2

    app_name = os.environ.get("FLOO_APP_NAME", "sico-digital-worker")
    timeout = int(os.environ.get("FLOO_SANDBOX_TIMEOUT", "600"))

    app = floo_sandbox.App.lookup(app_name, create_if_missing=True)
    sandbox = floo_sandbox.Sandbox.create(
        app=app,
        image=floo_sandbox.Image.debian_slim(),
        timeout=timeout,
    )
    try:
        sandbox.filesystem.write_text(TASK_SOURCE, "/tmp/task_step.py")
        process = sandbox.exec("python3", "/tmp/task_step.py")
        output = process.stdout.read()
        if output:
            print(output, end="" if output.endswith("\n") else "\n")
        return process.wait()
    finally:
        sandbox.terminate()


if __name__ == "__main__":
    sys.exit(main())
