## 🚀 How It Works

This project helps you:

- Capture Shoutcast stream metadata
- Extract clean Artist - Track titles
- Remove noisy debug/log lines
- Generate a clean playlist list

## 📡 Capture a Stream Log

Use mpv to dump stream metadata into a text file:

## Some smooth jazz here
mpv http://185.33.21.112:80/smoothjazz_128 > smooth_jazz_list.txt

Let it run as long as you want.
Stop it with CTRL+C.
Collect your raw file, clean it up using smoothies.py
