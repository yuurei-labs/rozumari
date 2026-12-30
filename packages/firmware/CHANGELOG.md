## @rozumari/firmware@0.3.5

### Patch Changes

- **Mobile:** Add top padding above the pill box command buttons.
- **Firmware:** Switch the WebSocket heartbeat to software ping and pong messages.
- **Dependencies:** Update Oxfmt, Oxlint, Turbo, Effect, and Isbot.

## @rozumari/firmware@0.3.4

### Bug Fixes

- Check not taken error
- Missing drop button label

## @rozumari/firmware@0.3.3

### Patch Changes

- improve i18n

## @rozumari/firmware@0.3.2

### Bug Fixes

- Open the discard gate after a failed drop, report the number of untaken pills, and preserve the standard message envelope when queued WebSocket emits are flushed.
- Show the untaken pill count in notification details and update the manual drop button to include medicine details in its payload.
- Show the untaken pill count in notification payloads.

## @rozumari/firmware@0.3.1

### Patch Changes

- Add firmware support for monitoring Wi-Fi signal strength on the display and showing dispensing results for each item.
- Add manual drawer and discard gate toggles, with localized status messages, and centralize stepper control.
- Fix WebSocket pong timeout accounting and adjust connection heartbeat timing; start the subscription task sooner.
- Correct discard stepper pin order and add an infrared sensor test utility.

## @rozumari/firmware@0.3.0

### Rozumari 0.3.0

This release marks the stable 0.3.0 milestone for Rozumari, bringing updates across the project's packages, documentation, dependencies, and hardware design.

### Changes

- **Documentation:** Updated and improved project documentation.
- **Dependencies:** Updated project dependencies across packages.
- **Hardware:** Adjusted the discard motor angle to improve the mechanical configuration.
- **Release:** Promoted the project to the stable 0.3.0 release.

## @rozumari/firmware@0.2.25

### Bug Fixes

- UI error
- Missing check pong received

## @rozumari/firmware@0.2.24

### Bug Fixes

- added ping websocket each 30s for check connection
- added update capacity after run drop
- update lcd layout

## @rozumari/firmware@0.2.23

### Bug Fixes & Improvements

- Update project dependencies.

### Firmware

- Prevent schedule status from being updated after execution.
- Add periodic WebSocket pings to detect connection loss.
- Fix parsing of chunked HTTP responses.
- Correct stepper motor rotation angle.

### API

- Add a missing unique index to the schedules table.

### Web

- Fix notification layout issues.
- Improve schedule time selection precision by reducing the time picker interval from 5 minutes to 1 minute.

### Mobile

- Improve schedule time selection precision by reducing the time picker interval from 5 minutes to 1 minute.

## @rozumari/firmware@0.2.22

### Patch Changes

- Bump deps
- Remove bot and ai
- Fix auth check in update schedule status
- Clean up

## @rozumari/firmware@0.2.21

### Patch Changes

- Trigger build

## @rozumari/firmware@0.2.20

### Patch Changes

- Added notifi dialog to lcd

## @rozumari/firmware@0.2.19

### Bug Fixes

- Update device info not sync
- Update device not update default value in form
- Cached old device info

## @rozumari/firmware@0.2.18

### Bug Fixes

- Update device info not sync
- Update device not update default value in form
- Cached old device info

## @rozumari/firmware@0.2.17

### Bug Fixes

- Update device info not sync
- Update device not update default value in form
- Cached old device info

## @rozumari/firmware@0.2.16

### Bug Fixes

- missing handle i18n

## @rozumari/firmware@0.2.15

### Patch Changes

- trigger build

## @rozumari/firmware@0.2.14

### Patch Changes

- Migrate SSE to Websocket
- Implement Websocket for mobile app

## @rozumari/firmware@0.2.13

### Bug Fixes

- Wrong i18n key

## @rozumari/firmware@0.2.12

### Patch Changes

- Trigger build

## @rozumari/firmware@0.2.11

### Patch Changes

- Fixed SSE connection drops caused by Vercel's connection duration limits.
- Increased SSE keep-alive interval to 20 seconds to improve connection stability.
- Added Google-style docstrings to Python firmware modules.

## @rozumari/firmware@0.2.10

### Bug Fixes

- gc collect make it crash

## @rozumari/firmware@0.2.9

### Bug Fixes

- build error

## @rozumari/firmware@0.2.8

### Bug Fixes

- Missing lib

## @rozumari/firmware@0.2.7

### Patch Changes

- Trigger build

### Patch Changes

- Refractor firmware
- Added new bluetooth communicate

### Patch Changes

- Fix default value of update form
- Added i18n

## @rozumari/firmware@0.2.6

### Patch Changes

- Trigger build

## @rozumari/firmware@0.2.5

### Patch Change

- Add GitHub Actions workflow to build and publish MicroPython firmware for Raspberry Pi Pico 2 W.
- Bump dependencies across packages.

## @rozumari/firmware@0.2.4

### Bug Fixes

- Fix missing CurrentUser dependency in get device info
- Added notification when emit message

## @rozumari/firmware@0.2.3

### Patch Changes

- Updated firmware
- Updated mobile app
- Completed bot features

## @rozumari/firmware@0.2.2

### Patch Changes

- Bump deps
- Update stepper rotate angel

### Patch Changes

- Update firmware

## @rozumari/firmware@0.2.1

### Patch Changes

- Bump deps

## @rozumari/firmware@0.2.0

### Minor Changes

- Fix app linking
- Fix dynamic app name

## @rozumari/firmware@0.1.12

### Patch Changes

- Fix bottom-sheet dont have safe area inset
- Change message payload format

## @rozumari/firmware@0.1.11

### Patch Changes

- Merged /devices and /devices/me api
- Added success and error messages for stream
- Update native components

### Bug Fixes

- Fixed some typing issues in the API
- Fixed bottom-sheet layout issues when keyboard is open

## @rozumari/firmware@0.1.10

### Bug Fixes

- Expo camera cannot scan qr due to enableMinifyInReleaseBuilds
- Fix memory allocation failed when render qr code

## @rozumari/firmware@0.1.9

### Bug Fixes

- QRCode scan error
- Add some i18n stuff

## @rozumari/firmware@0.1.8

### Patch Changes

- Showing link device QR when press button
- Bump expo version to 58

## @rozumari/firmware@0.1.7

### Patch Changes

- Update effect to rc 118
- Migrate new effect apis
- Update logic when (un)link device
- Update UI

## @rozumari/firmware@0.1.6

### Patch Changes

- Added schematic design
- Added PCB design

## @rozumari/firmware@0.1.5

### Patch Changes

- added buzzer
- fix i18n content

## @rozumari/firmware@0.1.4

### Patch Changes

- supported i18n for firmware

### Patch Changes

- Bump deps

## @rozumari/firmware@0.1.3

### Patch Changes

- Clamp capacity values to a minimum of zero during subtraction mode to prevent negative values.
- Update dispensing logic to track actual dropped item counts and immediately deduct slot capacity upon physical release.

## @rozumari/firmware@0.1.2

### Patch Changes

- Config timeout for drop and open pill box
- Fix default values for create schedule form

## @rozumari/firmware@0.1.1

### Patchs Changes

- added update-capcity api
- completed drop pill workflow

## @rozumari/firmware@0.1.0

### Minor Changes

- Bump all monorepo packages to version 0.1.0 baseline.
- Synchronize core services, clients, and internal shared libraries across the project.

## @rozumari/firmware@0.0.6

### Bug Fixes

- Remove postinstall command
- Bump firmware version

## @rozumari/firmware@0.0.5

### Added BLE Device Configuration & Fixed Multi-byte Payload Transmission

- Added BLE device configuration features and timezone-aware sync time selection.

- Fixed multi-byte BLE frame handling on React Native to correctly parse 16-bit device info payloads without truncation

- Upgraded firmware communication handlers to support 3-byte data frames for transmitting complete configuration states (UTC, language, and sync time)

- Optimized configuration builder and parser logic with robust fallback mechanisms to eliminate default value bottlenecks and parsing errors

## @rozumari/firmware@0.0.4

### Add core hardware and network components:

- Add buzzer module support
- Integrate API client for HTTP communication
- Implement real-time SSE streaming handler

## @rozumari/firmware@0.0.3

### Summary of Changes

- **`@rozumari/firmware`**: Added core firmware modules and essential hardware communication logic.
- **`@rozumari/api`**: Completed core functional APIs and main endpoint implementations.
- **Packages Patch Bump**: Patch update across `@rozumari/web`, `@rozumari/contract`, `@rozumari/ui`, `@rozumari/lib`, and `@rozumari/mobile` to align dependency versions.

## @rozumari/firmware@0.0.2

### Added core features and database migrations

- **Firmware**: Implemented core firmware functionalities for device interaction.
- **Schedule**: Added full schedule management support across API, Web, and Contracts.
- **Database**: Applied new database migrations.

## @rozumari/firmware@0.0.1

### First release

- Initialize monorepo workspace structure.
- Configure automated versioning and changelogs using Tegami.
