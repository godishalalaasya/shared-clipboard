# Shared Clipboard

I wanted an easy way to get text from my laptop to my phone, so I'm building a small web page for it. You save some text on one device and copy it on the other.

## Running it

You need Python 3.10 or newer, and both devices on the same Wi-Fi.

```bash
pip install flask
python app.py
```

On the laptop, open `http://localhost:8000`. On the phone, open `http://YOUR-LAPTOP-IP:8000`. You can find the IP with `ipconfig` (Windows), `ipconfig getifaddr en0` (Mac) or `hostname -I` (Linux).

## A warning

There's no password. Anyone on the same network can read and change what's saved. Use it only at home, don't put passwords in it, and stop it when you're done.

## Tests

```bash
python -m unittest
```

## My to-do list

- [x] Show a simple page with Flask on port 8000, on the laptop only, with debug mode off
- [x] Add a text box and Save button, showing saved text as plain text
- [x] Listen on `0.0.0.0` so my phone can open it
- [x] Add a Copy button that also works over plain HTTP
- [x] Keep the last five items
- [x] Reject empty or very long text, and add a Clear button
- [x] Write tests for saving, history and limits
