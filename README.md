This script sets up a simple weather-based static-color RGB LED configuration
for OpenRGB. The code was largely generated with GPT6 Luna via DuckDuckGo.

To enable:
0. Install this package with uv: `uv tool install --editable .`
0. Create a .env file with your LATITUDE and LONGITUDE
0. Copy the systemd unit to `~/.config/systemd/user/`
0. Point the systemd unit to your env file, or use the variables directly
0. Enable it: `systemctl --user enable --now openrgb-weather.service`
