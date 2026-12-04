# Sico-GUI Android harness

A single-file script that runs a [Sico-GUI](https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4)
model (0.8B, 2B, 4B or 9B) on an Android phone or emulator over `adb`, using the same prompt and action
protocol as in the [Sico-GUI technical report](../../../docs/papers/sico-gui.pdf).

Each step it takes a screenshot, sends the system prompt, the task, the summaries of previous steps and the
screenshot to the model, and executes the returned action. It stops when the model returns `status` or
`answer`, or after 50 steps.

> [!WARNING]
> The model acts on a real device. Use an emulator or a test phone without personal accounts, and press
> `Ctrl+C` to stop it at any time.

## 1. Install adb

| OS | Command |
|---|---|
| Windows | `winget install Google.PlatformTools` |
| macOS | `brew install --cask android-platform-tools` |
| Linux | `sudo apt install android-tools-adb` |

Or download [Platform-Tools](https://developer.android.com/tools/releases/platform-tools) and add it to `PATH`.

## 2. Connect a device

- **Phone:** enable *Developer options* (tap *Build number* seven times), turn on *USB debugging*, connect by
  USB and accept the prompt on the phone.
- **Emulator:** start a virtual device from Android Studio's *Device Manager*, or `adb connect <host>:<port>`
  for a remote one.

`adb devices` must list the device as `device`. Keep the screen unlocked and in portrait orientation.

## 3. Serve the model

```bash
pip install "vllm==0.24.0"
vllm serve microsoft/Sico-GUI-2B \
  --max-model-len 65536 \
  --limit-mm-per-prompt '{"image": 5, "video": 1}' \
  --default-chat-template-kwargs '{"enable_thinking": true}'
```

## 4. Run

```bash
pip install -r requirements.txt
python sico_gui.py --task "Turn on Wi-Fi"
```

Options: `--base-url` (default `http://localhost:8000/v1`), `--model` (default `microsoft/Sico-GUI-2B`),
`--device` (adb serial, when several devices are attached), `--max-steps` (default 50).

Text input uses `adb shell input text`, which types ASCII only.
