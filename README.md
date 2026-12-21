[English](./docs/README.md) | [Tiếng Việt](./docs/README.vi.md)

# Rozumari (ローズマリー) — Medication Box Supporting the Elderly and Patients

<p align="center">
  <a href="https://github.com/yuurei-labs/rozumari/releases?q=%22%40rozumari%2Fapi%22&expanded=true">
    <img src="https://img.shields.io/github/package-json/v/yuurei-labs/rozumari?filename=apps%2Fapi%2Fpackage.json&label=%40rozumari%2Fapi" alt="Version API">
  </a>
  <a href="https://github.com/yuurei-labs/rozumari/releases?q=%22%40rozumari%2Fweb%22&expanded=true">
    <img src="https://img.shields.io/github/package-json/v/yuurei-labs/rozumari?filename=apps%2Fweb%2Fpackage.json&label=%40rozumari%2Fweb" alt="Version Web">
  </a>
  <a href="https://github.com/yuurei-labs/rozumari/releases?q=%22%40rozumari%2Fmobile%22&expanded=true">
    <img src="https://img.shields.io/github/package-json/v/yuurei-labs/rozumari?filename=apps%2Fmobile%2Fpackage.json&label=%40rozumari%2Fmobile" alt="Version Mobile">
  </a>
  <a href="https://github.com/yuurei-labs/rozumari/releases?q=%22%40rozumari%2Ffirmware%22&expanded=true">
    <img src="https://img.shields.io/github/package-json/v/yuurei-labs/rozumari?filename=packages%2Ffirmware%2Fpackage.json&label=%40rozumari%2Ffirmware" alt="Version Firmware">
  </a>
  <a href="./LICENSE">
    <img src="https://img.shields.io/github/license/yuurei-labs/rozumari" alt="License">
  </a>
</p>

Rozumari is an IoT-based medication management and dispensing system developed to support elderly people and patients in following their medication schedules. It combines an automated pillbox, embedded firmware, a backend service, and web and mobile applications to help users follow prescribed schedules and let caregivers monitor device and dispensing status.

## Demo

Watch the system demonstration:

[![Rozumari demo video](https://img.youtube.com/vi/syscZir9Iwc/hqdefault.jpg)](https://youtu.be/syscZir9Iwc?si=fBr9QWwq3Cb5etOe)

## Project information

- **Project title:** Medication Box Supporting the Elderly and Patients
- **Course code:** 422001423801
- **Supervisor:** M.Sc. Tran Hong Vinh

### Team members

| Student ID | Name        | Responsibility |
| ---------- | ----------- | -------------- |
| 22653991   | Tran Tien   | Software       |
| 22637811   | Dao Anh Huy | Hardware       |

## Main capabilities

### Medication schedules

- Create medication schedules with date ranges, weekdays, and scheduled times.
- Configure one or more medicines for a schedule slot, including the required quantity.
- Support required and optional dispensing items.
- View and update schedules, including the schedules due today.

### Automated dispensing device

- Dispense scheduled medicine using the device's motorized mechanism.
- Use infrared sensors to detect medicine passing through the dispensing path and to check the collection area.
- Compare the detected drop count with the configured quantity and record the dispensing outcome.
- Use a drawer mechanism and buzzer to notify the user that medicine is ready for collection.
- Show the current device state, schedule information, and user messages on the LCD.

The device observes dispensing and collection-related signals. It **does not confirm that a person has swallowed the medicine**.

### Device setup and inventory

- Provision and manage devices from the backend.
- Link or unlink a device to a user through the device-linking flow and QR code.
- Configure device Wi-Fi and settings through Bluetooth Low Energy (BLE).
- Manage compartments and their medicine quantities.
- Update inventory through replacement, addition, and subtraction operations; successful dispensing can decrement the corresponding compartment quantity.

### Web and mobile applications

- Manage accounts, devices, compartments, and medication schedules.
- Review dispensing status and schedule progress.
- View notifications and unread notification counts.
- Provide administration screens for user and device management.

### Notifications and real-time communication

- Store device and system notifications with information, warning, and error levels.
- View notification history in the mobile application.
- Use WebSocket communication for real-time events and commands across the system.
- Synchronize device information and schedules between the backend and firmware.

## System architecture

Rozumari is organized into four main layers:

1. **Embedded device:** Microcontroller firmware controls the display, motorized dispensing mechanism, buzzer, buttons, and infrared sensors.
2. **Backend:** A Bun and TypeScript service built with Effect provides authentication, user and device management, medication schedules, inventory operations, notifications, and real-time communication. Drizzle ORM is used for persistence with PostgreSQL.
3. **Client applications:** A React web dashboard and a React Native/Expo mobile application provide system management and monitoring.
4. **Shared packages:** Shared API contracts, libraries, and UI components keep data structures and behavior consistent across applications.

## Technology stack

| Area | Technologies |
| --- | --- |
| Backend | Bun, TypeScript, Effect, Effect HTTP API |
| Database | PostgreSQL, Drizzle ORM |
| Web | React, React Router |
| Mobile | React Native, Expo Router, TanStack Query |
| Firmware | MicroPython, ST7735 display, BLE, motor and sensor control |
| Real-time | WebSocket |
| Monorepo | Bun workspaces, Turborepo |
| Hardware design and bill of materials | EDA project files, [bill of materials](./docs/bom.pdf) |

## Repository structure

```text
.
├── apps/
│   ├── api/        # Backend API and real-time services
│   ├── mobile/     # Mobile application
│   └── web/        # Web dashboard
├── packages/
│   ├── contract/   # Shared API contracts and schemas
│   ├── eda/        # Electronic design files
│   ├── firmware/   # MicroPython device firmware
│   ├── lib/        # Shared utilities
│   └── ui/         # Shared UI components
├── docs/           # Project documentation
├── LICENSE
└── README.md
```

## Current scope and limitations

- Dispensing results are inferred from device sensors and interaction signals; they are not proof of medication ingestion.
- Notification history is available in the application. Do not interpret this as confirmation that mobile push notifications or caregiver email alerts are configured.

## Future work

Potential improvements include more reliable pill identification, automatic inventory measurement, voice interaction, support for multiple patient profiles per device, and richer adherence analytics. These are future directions rather than claims about currently implemented features.

## License

Rozumari is distributed under the Apache License 2.0. See [LICENSE](./LICENSE) for details.
