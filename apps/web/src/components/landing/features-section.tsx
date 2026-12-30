import {
  BellRingIcon,
  BluetoothIcon,
  CalendarClockIcon,
  PackageIcon,
  ScanLineIcon,
  SmartphoneIcon,
} from '@rozumari/ui/components/icons'
import { Typography } from '@rozumari/ui/components/typography'

import { SectionHeading } from './section-heading'

const features = [
  {
    icon: CalendarClockIcon,
    title: 'Flexible schedules',
    description:
      'Date ranges, weekdays and several medicines in the same time slot.',
  },
  {
    icon: ScanLineIcon,
    title: 'Counted dispensing',
    description:
      'The detected count is compared with the scheduled quantity, and the outcome is recorded.',
  },
  {
    icon: BellRingIcon,
    title: 'Clear reminders',
    description: 'A buzzer and an on-device screen say when pills are ready.',
  },
  {
    icon: PackageIcon,
    title: 'Compartment inventory',
    description:
      'Keep track of what is in each compartment and how much is left.',
  },
  {
    icon: SmartphoneIcon,
    title: 'Web and mobile',
    description:
      'Manage devices and schedules, dispense on demand and review notifications.',
  },
  {
    icon: BluetoothIcon,
    title: 'Simple setup',
    description:
      'Link a box with its QR code and configure Wi-Fi over Bluetooth.',
  },
]

export function FeaturesSection() {
  return (
    <section
      id='features'
      className='container space-y-12 px-6 py-20 lg:px-8 lg:py-28'
    >
      <SectionHeading
        eyebrow='Features'
        title='Built for the patient and the caregiver.'
      />

      <ul className='grid gap-4 sm:grid-cols-2 lg:grid-cols-3'>
        {features.map((feature) => (
          <li
            key={feature.title}
            className='space-y-3 rounded-2xl border bg-card p-6'
          >
            <span className='flex size-10 items-center justify-center rounded-lg bg-accent text-accent-foreground'>
              <feature.icon className='size-5' aria-hidden='true' />
            </span>
            <Typography variant='h3' className='text-lg'>
              {feature.title}
            </Typography>
            <Typography className='text-sm text-muted-foreground'>
              {feature.description}
            </Typography>
          </li>
        ))}
      </ul>

      <Typography className='border-l-2 border-primary pl-4 text-sm text-muted-foreground'>
        The box observes dispensing and collection signals. It does not confirm
        that a pill has been swallowed, and it is a student prototype, not a
        certified medical device.
      </Typography>
    </section>
  )
}
