This script sets up a simple weather-based static-color RGB LED configuration
for OpenRGB. The code was largely generated with GPT6 Luna via DuckDuckGo.

To enable:

0. Install OpenRGB. Enable the server. Hint: You can enable the server when OpenRGB starts by passing the `--server` flag in the startup options.
1. Install this package with uv: `uv tool install --editable .`
2. Create a .env file with your LATITUDE and LONGITUDE
3. Copy the systemd unit to `~/.config/systemd/user/`
4. Point the systemd unit to your env file, or use the variables directly
5. Enable it: `systemctl --user enable --now openrgb-weather.service`

This repo was created in accordance with [the cubething ai policy.](https://cubething.dev/ai)
