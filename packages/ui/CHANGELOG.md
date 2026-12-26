## @rozumari/ui@0.3.1

### Bug Fixes

- Fix application crashes caused by incompatible Base UI platform detection.
- Pin @base-ui/react to ~1.9.0 to resolve a toLowerCase runtime error introduced in 1.10.0.

## @rozumari/ui@0.3.0

### Rozumari 0.3.0

This release marks the stable 0.3.0 milestone for Rozumari, bringing updates across the project's packages, documentation, dependencies, and hardware design.

### Changes

- **Documentation:** Updated and improved project documentation.
- **Dependencies:** Updated project dependencies across packages.
- **Hardware:** Adjusted the discard motor angle to improve the mechanical configuration.
- **Release:** Promoted the project to the stable 0.3.0 release.

## @rozumari/ui@0.2.11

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

## @rozumari/ui@0.2.10

### Patch Changes

- Bump deps
- Remove bot and ai
- Fix auth check in update schedule status
- Clean up

## @rozumari/ui@0.2.9

### Patch Changes

- Send sync schedule command if updated / created schedule is today

## @rozumari/ui@0.2.8

### Patch Changes

- Migrate SSE to Websocket
- Implement Websocket for mobile app

## @rozumari/ui@0.2.7

### Patch Change

- Add GitHub Actions workflow to build and publish MicroPython firmware for Raspberry Pi Pico 2 W.
- Bump dependencies across packages.

## @rozumari/ui@0.2.6

### Patch Changes

- Bump deps
- Fixes CurrentUser and CurrentDevice deps

## @rozumari/ui@0.2.5

### Patch Changes

- Bump deps
- Update stepper rotate angel

## @rozumari/ui@0.2.4

### Patch Changes

- Fix Ble
- Optimize Ble handler

## @rozumari/ui@0.2.3

### Patch Changes

- Bump deps

## @rozumari/ui@0.2.2

### Patch Changes

- Bump deps
- Added email templates
- Added verify email after register feature

## @rozumari/ui@0.2.1

### Patch Chanages

- Bump deps

## @rozumari/ui@0.2.0

### Minor Changes

- Fix app linking
- Fix dynamic app name

## @rozumari/ui@0.1.5

### Patch Changes

- Fix bottom-sheet dont have safe area inset
- Change message payload format

## @rozumari/ui@0.1.4

### Patch Changes

- Merged /devices and /devices/me api
- Added success and error messages for stream
- Update native components

### Bug Fixes

- Fixed some typing issues in the API
- Fixed bottom-sheet layout issues when keyboard is open

## @rozumari/ui@0.1.3

### Patch Changes

- added oauth with Twitter and Github

## @rozumari/ui@0.1.2

### Bug Fixes

- Expo camera cannot scan qr due to enableMinifyInReleaseBuilds
- Fix memory allocation failed when render qr code

## @rozumari/ui@0.1.1

### Patch Changes

- Update effect to rc 118
- Migrate new effect apis
- Update logic when (un)link device
- Update UI

## @rozumari/ui@0.1.0

### Minor Changes

- Bump all monorepo packages to version 0.1.0 baseline.
- Synchronize core services, clients, and internal shared libraries across the project.

## @rozumari/ui@0.0.9

### Patchs

- added drop pill directly
- added home screen for mobile app
- improve UI

## @rozumari/ui@0.0.8

### Patches

- Updated contract
- Fix UI

## @rozumari/ui@0.0.7

### Bug Fixes and Improvements

- Fixed various UI issues and errors.
- Improved UI component stability and consistency.

## @rozumari/ui@0.0.6

### Patch Changes

- **@rozumari/mobile**: Added BLE connection handling with Bluetooth permissions and device state checks.
- **@rozumari/ui**: Added `Select` component supporting single/multi-selection with bottom sheet modal UI.

## @rozumari/ui@0.0.5

### Feature Additions & Mobile Navigation Restructuring

### `@rozumari/api`

- Added endpoint for fetching unread notifications count.

### `@rozumari/web`

- Fixed and polished UI layouts and styling across core components.

### `@rozumari/mobile`

- Added schedule viewing feature.
- Implemented notification management flow (list view and detail inspector).
- Restructured navigation architecture: organized root-level tabs with nested stack navigators for improved screen isolation and deep linking.

### Setup & Migration

- Set up the mobile app architecture with Expo, React Native, and Uniwind, and migrated key UI components from Web (Shadcn UI / Base-UI) to React Native.
- **Expo & Uniwind Integration**: Initialized Expo architecture with Uniwind styling and Metro bundler configuration.

### Component Migration

- **`Typography`**: Added `TypographyContext` to prevent style recursion and implemented native A11y roles (`header`, `aria-level`).
- **`Card`**: Converted layout from CSS Grid to Flexbox; isolated `CardTitle` and `CardDescription` via `Typography` to eliminate selector recursion.
- **`Avatar`**: Refactored to Flexbox with auto-scaling container support (`size-*`) and active image load state handling (`isLoaded`, `hasError`).
- **`Checkbox`**: Replaced Web primitives with `Pressable` and `lucide-react-native`; added native touch target sizes and A11y states.
- **`Input`**: Migrated to `TextInput` with explicit padding resets (`p-0`), JS-driven focus rings, and proper `placeholderTextColor` mapping.
- **`RadioGroup`**: Introduced context-driven state management and expanded touch target bounds across both control and label.

## @rozumari/ui@0.0.4

### Fix various UI errors and component rendering glitches:

- Resolved layout alignment and spacing issues in core UI components.
- Updated skeleton fallbacks to match exact component structures.
- Improved overall visual stability and edge-case handling.

## @rozumari/ui@0.0.3

### Add schedules management and schedule creation pages

- Added schedules view with weekly navigation, skeleton loading, and empty states
- Created form for setting up medication dispensing schedules with compartment items and time pickers
- Updated API contracts and UI components to support schedule management

### Implement user and admin dashboards with real-time analytics charts and low stock alerts.

- Added `AdminDashboard` component featuring medication schedule metrics, device connectivity status, and alert logs using Shadcn Charts.
- Added `UserDashboard` component displaying daily dose schedules, device status, notifications, and low-stock medicine compartment alerts.
- Added in-memory repository implementations and contracts for dashboard data querying.

## @rozumari/ui@0.0.2

### Summary of Changes

- **`@rozumari/firmware`**: Added core firmware modules and essential hardware communication logic.
- **`@rozumari/api`**: Completed core functional APIs and main endpoint implementations.
- **Packages Patch Bump**: Patch update across `@rozumari/web`, `@rozumari/contract`, `@rozumari/ui`, `@rozumari/lib`, and `@rozumari/mobile` to align dependency versions.

## @rozumari/ui@0.0.1

### Initialized Web Application Architecture

- **Web App Structure:** Initialized core architecture powered by **React Router v8**, **Tailwind CSS**, and **shadcn/ui**.
- **Monorepo Integration:** Established cross-package linkages across:
  - `@rozumari/web`: Main web application routes and setup.
  - `@rozumari/ui`: Shared component layer with Tailwind and shadcn styling.

### Introduced initial suite of 20 core UI components for `@rozumari/ui`:

- **Form Controls:** `Button`, `Checkbox`, `Field`, `Input`, `Label`, `RadioGroup`, `Select`, `Switch`
- **Overlays & Feedback:** `AlertDialog`, `Dialog`, `DropdownMenu`, `Sheet`, `Toast`, `Tooltip`
- **Navigation & Layout:** `Card`, `Separator`, `Sidebar`, `Tabs`
- **Data Display:** `Avatar`, `Skeleton`, `Table`, `Typography`
