# ET-Core for Home Assistant

Connect ESP32 devices to Home Assistant over your local network. ET-Core creates entities for lights, switches, fans and sensors, and adds a sidebar panel for checking signal strength, last contact and device status.

This is the Home Assistant package for [ET-Core](https://github.com/mantiz010/ET-Core). The [Arduino libraries](https://github.com/mantiz010/ET-Core/releases/latest) and [ESP32 project guides](https://electronicstech.co.nz/projects) are available separately.

## Before you install

- Back up Home Assistant. If you already run the 0.5 beta, keep that version. This package follows the stable 0.4 series.
- Use a board running ET-Core firmware and a LAN that allows UDP communication with Home Assistant.
- Keep your current network key when adding devices to an existing hub.

<!-- ha-marketplace:exclude-start -->

## Install from Home Assistant Marketplace

[![Open ET-Core in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=mantiz010&repository=ET-Core-Home-Assistant&category=integration)

Use the button above or follow these steps in Home Assistant 2026.11 or later.

1. As an administrator, open **Settings → Marketplace → Add from link**. Connect GitHub if prompted.
2. Enter `https://github.com/mantiz010/ET-Core-Home-Assistant` and select **Add**. Choose **Integration** if prompted.
3. Open **ET-Core**, choose **Install** and confirm. Restart Home Assistant if prompted.

For a manual installation, copy the [etcore folder](custom_components/etcore) into `/config/custom_components/` and restart Home Assistant. Check that the file is at `/config/custom_components/etcore/manifest.json`.

<!-- ha-marketplace:exclude-end -->

## Connect your first board

Open the setup dialog or go to **Settings → Devices & services → Add integration → ET-Core**.

1. For a new hub, download the [key generator](https://github.com/mantiz010/ET-Core/releases/latest/download/ETCore-Key-Generator.html) and open it offline. Save the 64-character hexadecimal key privately.
2. Enter the same key in Home Assistant and the device firmware. Keep UDP port **5560** on both unless you configured another port.
3. Open **ET-Core** in the sidebar. Check that the board appears online, then confirm its readings under **Settings → Devices & services → ET-Core**.

If the board stays offline, check the key, port and local network connectivity. Keep Wi-Fi credentials and keys out of screenshots and issue reports.

For Marketplace installs, check **Settings → Updates** and restart Home Assistant after updating the integration.

## Package details

Version **0.4.8** is based on the [stable ET-Core 0.4.6 integration](https://github.com/mantiz010/ET-Core/tree/v0.4.6/homeassistant/custom_components/etcore). The existing ESP32 firmware can stay in place. This release includes the following changes.

- Setup and settings mask your network key. Enter 64 hexadecimal characters or clear the field to turn off encryption. Spaces alone are rejected.
- Only administrators can run `etcore.send_command` directly. Automations can still use it. Other users can still control devices through their usual entities.
- ET-Core can only be added once.

An isolated Home Assistant 2026.12.2 test checked a fresh installation, an upgrade from 0.4.7 and a restart using a simulated relay. Existing device and entity IDs were preserved.

## Licence

The ET-Core Home Assistant integration is available under the [MIT licence](LICENSE).
