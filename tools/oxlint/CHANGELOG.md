## @rozumari/oxlint@0.3.0

### Rozumari 0.3.0

This release marks the stable 0.3.0 milestone for Rozumari, bringing updates across the project's packages, documentation, dependencies, and hardware design.

### Changes

- **Documentation:** Updated and improved project documentation.
- **Dependencies:** Updated project dependencies across packages.
- **Hardware:** Adjusted the discard motor angle to improve the mechanical configuration.
- **Release:** Promoted the project to the stable 0.3.0 release.

## @rozumari/oxlint@0.2.1

### Patch Changes

- Refractor firmware
- Added new bluetooth communicate

## @rozumari/oxlint@0.2.0

### Minor Changes

- Fix app linking
- Fix dynamic app name

## @rozumari/oxlint@0.1.1

### Patch Changes

- Update effect to rc 118
- Migrate new effect apis
- Update logic when (un)link device
- Update UI

## @rozumari/oxlint@0.1.0

### Minor Changes

- Bump all monorepo packages to version 0.1.0 baseline.
- Synchronize core services, clients, and internal shared libraries across the project.

## @rozumari/oxlint@0.0.3

### Add device management module

- Introduce endpoints to list all devices and fetch a device by ID
- Add contract schemas and linting configurations for device endpoints

## @rozumari/oxlint@0.0.2

### Fix OAuth authentication flow and client-side cookie assignment.

- **api / contract**: Add `POST /api/auth/exchange` endpoint to exchange OAuth token and properly set Partitioned HTTP-only auth cookies on client-initiated fetch requests.
- **web**: Handle OAuth token exchange client-side, clear search params on completion, and switch between login form and OAuth handling states.
- **oxlint**: Update linting rules.

## @rozumari/oxlint@0.0.1

### First release

- Initialize monorepo workspace structure.
- Configure automated versioning and changelogs using Tegami.
