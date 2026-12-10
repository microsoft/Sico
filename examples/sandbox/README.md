# Sandbox Examples

These examples target the sandbox-client API surface protected by HMAC headers.

## Scripts

- `python3 -m examples.sandbox.apply_and_release`
- `python3 -m examples.sandbox.floo_remote_execution`

## Environment

- `BASE_URL`: defaults to `http://localhost:8080`
- `SANDBOX_CLIENT_ID`: defaults to `test-client`
- `SANDBOX_CLIENT_SECRET_<CLIENT_ID>`: required; for the default client this is
  `SANDBOX_CLIENT_SECRET_TEST_CLIENT`
- `.env.example` already ships `SANDBOX_CLIENT_SECRET_TEST_CLIENT` so the default
  example wiring matches out of the box once you copy `.env.example` to `.env`
- Python examples auto-load the repo-root `.env`, so you do not need an extra
  `export SANDBOX_CLIENT_SECRET_TEST_CLIENT=...` step for the default flow
- `AGENT_INSTANCE_ID`: defaults to `2`, matching the seeded tester instance
- `SANDBOX_TYPE`: defaults to `emulator`

## Prerequisite

`apply_and_release` can only lease sandboxes that have already been assigned to
the target instance. With the defaults above, make sure at least one
`emulator` sandbox is assigned to agent instance `2` before you run the script.

If the script prints `No sandbox was allocated. Nothing to release.`, the HMAC
auth path worked, but no matching sandbox was available for that instance.

The script signs each request using the same `clientID|timestamp|nonce` payload
shape enforced by the backend middleware.

## Floo remote execution

`floo_remote_execution` is the remote counterpart to the lease flow above:
instead of leasing a sandbox Sico already manages (the Linux workstation or
emulator types), it creates an isolated [Floo](https://getfloo.com) sandbox
on demand, writes a task file into it, executes it, and terminates the
sandbox. It suits Digital Worker steps that need code execution when no
local workstation sandbox is available.

Unlike the other examples, this one needs one third-party package:

```bash
pip install floo-sandbox
export FLOO_KEY=...        # a Floo API key; FLOO_API_KEY also works
# export FLOO_ORG_ID=...   # only for a personal key: the org to act in
python3 -m examples.sandbox.floo_remote_execution
```

Optional environment:

- `FLOO_APP_NAME`: Floo app the sandbox is created under, defaults to
  `sico-digital-worker` (created if missing)
- `FLOO_SANDBOX_TIMEOUT`: sandbox timeout in seconds, defaults to `600`
