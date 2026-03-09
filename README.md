# Innioasis Y1 Scripts

## File Fixer

### Features

* **Common features among formats:**

  * Changes cover if greater than 240x240 (recommended size for Innioasis Y1)

* **flac**

  * Changes cover size
  * These are changed due to issues I faced on rockbox. It is better to keep these options even for stock firmware as these are the max handle quality the device can handle:

    * Changes sample rate if it is greater than 44100 Hz
    * Changes sample format if it is not s16

* **mp3**

  * Changes cover size

* **m4a**

  * Converts to flac format if the codec inside the container is flac, and fixes the newly created flac (This is often useful for Dolby Atmos files)

### First Use

This script requires ffmpeg to be installed and available in your system PATH.

To use the file fixer script, first install ffmpeg and requirements:

#### **Using [uv](https://docs.astral.sh/uv/) (recommended)**

If using uv, just run `main.py` inside the `file-fixer` folder:

```bash
uv run main.py
```

#### **Using pip**

First create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```bash
# Linux/Mac
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Then install requirements:

```bash
pip install -r requirements.txt
```

While still inside the virtual environment, run `main.py` inside the `file-fixer` folder:

```bash
python main.py
```

### Usage

**Examples:**

* To fix music files inside a folder:

```bash
python main.py -P /home/username/Music/
```

* To fix music files inside a folder as well as its subdirectories:

```bash
python main.py -sP /home/username/Music/
```
