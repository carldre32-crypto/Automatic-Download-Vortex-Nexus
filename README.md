🇺🇸 English | [🇧🇷 Português](README.pt-BR.md)

# Manual Download Bot (Nexus Mods + Vortex)

**Automatic mod collection downloads for the free (non-Premium) Nexus Mods plan with Vortex.**

On the free plan, Vortex can't auto-download collections: for every single mod you have to click **Download manually** in Vortex and then **Slow download** on the Nexus Mods page. A collection can have hundreds of mods (e.g. 318), so this bot does those clicks for you.

It runs in a loop:

1. Looks for the **Download manually** button on screen (Vortex window) and clicks it.
2. Looks for the **Slow download** button on screen (Nexus Mods page in your browser) and clicks it.
3. Waits 3 seconds and goes back to step 1.

If it can't find a button, it just keeps waiting until it shows up. It never scrolls or touches anything else.

> ⚠️ **Warning:** Nexus Mods' terms of service prohibit automated downloading. Use at your own risk; your account may be suspended. The official alternative is the Premium plan, which downloads collections automatically.

---

## Requirements

- Windows
- [Python 3.8+](https://www.python.org/downloads/) (check **"Add Python to PATH"** during install)
- Vortex and your browser open at the same time, on the main monitor

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
pip install pyautogui pillow opencv-python
```

## Preparing the images

The bot finds the buttons by image, so you need two screenshots **from your own screen** (size and theme vary from PC to PC):

1. Open Vortex until the **Download mod** window appears.
2. Press `Win + Shift + S` and crop **only the "Download manually" button**.
3. Save it as `manual.png` in the project folder.
4. Open the mod page on Nexus Mods until the screen with the two plans appears.
5. Crop **only the "Slow download" button** and save it as `slow.png` in the same folder.

Tips for a good crop:

- Crop just the button, with little margin.
- Use the same browser zoom when cropping and when running the bot (e.g. 100%).
- The "Slow download" button must be visible without scrolling. If it isn't, zoom out (`Ctrl -`) before cropping.

## Usage

1. Place Vortex and your browser side by side, with neither covering the other's button.
2. Open a terminal in the project folder and run:

   ```bash
   python bot_download.py
   ```

3. Start the collection install in Vortex. The bot handles the clicks.
4. Avoid using the mouse while the bot runs, since it moves the cursor to click.

## How to stop

- Press `Ctrl + C` in the terminal, **or**
- Move the mouse to the **top-left corner** of the screen (PyAutoGUI's safety feature).

## Configuration

At the top of `bot_download.py`:

| Variable | Default | What it does |
|---|---|---|
| `CONFIANCA` | `0.8` | Matching precision. If it can't find the button, lower it (`0.7`). If it clicks the wrong spot, raise it (`0.9`). |
| `PAUSA_BUSCA` | `0.5` | Seconds between search attempts. |
| `PAUSA_CICLO` | `3` | Seconds to wait after the two clicks. |

## Troubleshooting

- **Doesn't click anything:** redo the crops with the same zoom and theme you're using now, or lower `CONFIANCA`.
- **`confidence` error:** install OpenCV with `pip install opencv-python`.
- **Can't find the button on a second monitor:** PyAutoGUI works best on the main monitor, so move the windows there.
- **Clicks the wrong button:** raise `CONFIANCA` and crop the image more tightly.

## Structure

```
.
├── bot_download.py   # the bot
├── manual.png        # crop of the "Download manually" button (you create it)
├── slow.png          # crop of the "Slow download" button (you create it)
├── README.md         # English
└── README.pt-BR.md   # Português
```

## License

Pick a license (e.g. MIT) before publishing.
