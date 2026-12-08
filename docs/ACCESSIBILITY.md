# Accessibility

Rozumari is a medication-management system used by patients and caregivers. Accessibility is a functional requirement: users must be able to understand schedules, medication compartments, and missed-dose or incorrect-compartment alerts.

## Scope

Apply these guidelines to:

- The web dashboard in `apps/web`
- The mobile application in `apps/mobile`
- Shared components in `packages/ui`
- Firmware notifications, the LCD display, buzzer, and physical compartments
- Email and push-notification content
- Project documentation and media

## User experience requirements

### Structure and navigation

- Use semantic HTML for landmarks, headings, lists, tables, forms, and dialogs.
- Give every interactive control a descriptive accessible name.
- Preserve a logical keyboard and screen-reader reading order.
- Do not make medication actions depend on hover, drag, or precise motion.
- Ensure all web features are usable with a keyboard. Keep focus visible and return it to a predictable location after dialogs, menus, or actions close.
- Avoid positive `tabindex` values.

### Forms and medication information

- Use visible labels rather than placeholder text alone.
- Associate validation messages with their fields using accessible descriptions or live regions.
- Do not communicate dose status by color alone. Include text and, where useful, icons with alternative text.
- Clearly identify medication, compartment, schedule, date, and time in labels and confirmation summaries.
- Make destructive or sensitive actions, such as cancelling a dose or changing a caregiver, require clear confirmation.
- Preserve a user's edits if validation fails.

### Visual presentation

- Provide sufficient contrast for text, controls, icons, and state indicators.
- Support text resizing and browser zoom without loss of content or functionality.
- Do not use flashing or rapidly animated content. If motion is needed, provide a non-motion alternative and respect reduced-motion preferences.
- Use spacing and touch targets large enough for users with limited dexterity.
- Avoid layouts that become difficult to use in small viewports or when system text size is increased.

### Audio and device alerts

- Never rely on sound as the only reminder or alert mechanism.
- Provide a visible or haptic notification for every audible medication reminder where the platform supports it.
- Do not allow repeated alerts to be unexpectedly loud or difficult to stop.
- Make buzzer patterns distinguishable and document their meaning. Also show the same information on the LCD.
- On-device text should be concise, high contrast, and readable at an appropriate viewing distance.
- Where possible, allow alert and reminder styles to be configured by users or caregivers.

### Notifications

- Use concise, specific notification titles and messages.
- State the patient or profile, compartment, medication, and required action where applicable.
- Avoid alarms that imply an action occurred when only a reminder or failed synchronization occurred.
- Preserve a text-only equivalent for visual notification content.

## Development checklist

Before merging a change that affects user-facing behavior:

- [ ] Run automated accessibility checks for web changes.
- [ ] Test keyboard-only navigation and visible focus states.
- [ ] Test at 200% zoom and at common mobile text sizes.
- [ ] Test with screen readers available on supported platforms.
- [ ] Verify labels, names, roles, states, and validation messages.
- [ ] Check that every status is available without relying on color.
- [ ] Verify that dialogs, menus, and popovers manage and restore focus.
- [ ] Verify that audio reminders have a visual and, where supported, haptic equivalent.
- [ ] Check that notifications remain understandable when read aloud or viewed in notification history.
- [ ] Review firmware LCD text, timers, and buzzer patterns in low-vision and noisy environments.
- [ ] Test with reduced motion and no animation enabled.
- [ ] Confirm that documentation and diagrams include useful text alternatives.

## Testing guidance

### Web

Use browser accessibility tooling and assistive technology for manual verification. Automated tooling can catch missing names and structural issues, but it cannot replace keyboard and screen-reader testing.

At minimum, verify:

1. Sign-in and account recovery
2. Medication schedule creation and editing
3. Compartment configuration
4. Missed-dose and incorrect-compartment alerts
5. Caregiver notification settings
6. Adherence history and filtering
7. Confirmation and error dialogs

### Mobile

Test VoiceOver and TalkBack when the relevant platform APIs are available. Verify dynamic text sizing, screen-reader focus order, button labels, notification handling, and controls with a screen-reader enabled.

### Firmware and hardware

Perform hands-on testing for:

- LCD visibility in low light and direct sunlight
- Display readability for users with low vision
- Buzzer audibility and volume ranges
- Tactile and visual compartment-state cues
- Operation without reliance on a single sense
- Safe behavior when a reminder is missed or synchronization fails

## Content and media

- Use meaningful link text; do not use “click here.”
- Provide concise alt text for informative images and blank alt text for decorative images.
- Add captions and transcripts for instructional or notification videos.
- Do not rely only on diagrams or screenshots to convey project setup or safety instructions.
- When reporting accessibility barriers in issues or discussions, include platform, assistive technology, browser or app version, and steps to reproduce.

## Standards

Where applicable, the project aims to meet WCAG 2.2 AA for web content and relevant platform accessibility guidance for mobile and embedded-device interfaces.

Accessibility requirements may change for a physical medical-adjacent device. Safety-critical behavior should be reviewed with caregivers and intended users before release. An accessible interface does not ensure safe behavior without appropriate testing, validation, and failure-handling plans.
