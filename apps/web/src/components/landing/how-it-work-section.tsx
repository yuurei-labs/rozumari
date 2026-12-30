import { Typography } from '@rozumari/ui/components/typography'

import { SectionHeading } from './section-heading'

const steps = [
  {
    title: 'Set the schedule',
    description:
      'Fill the compartments, then choose days, times and quantities on the web or mobile app.',
  },
  {
    title: 'Dispense and count',
    description:
      'At the scheduled time the box releases the pills and an infrared sensor counts them.',
  },
  {
    title: 'Remind',
    description:
      'The tray opens and the buzzer sounds until the button is pressed or time runs out.',
  },
  {
    title: 'Check and report',
    description:
      'A second sensor looks for leftover pills, and the result is saved for the caregiver.',
  },
]

export function HowItWorkSection() {
  return (
    <section id='how-it-works' className='border-y bg-muted/40'>
      <div className='container space-y-12 px-6 py-20 lg:px-8 lg:py-28'>
        <SectionHeading
          eyebrow='How it works'
          title='Four steps, from schedule to report.'
        />

        <ol className='grid gap-8 sm:grid-cols-2 lg:grid-cols-4'>
          {steps.map((step, index) => (
            <li key={step.title} className='space-y-3'>
              <div className='flex items-center gap-3' aria-hidden='true'>
                <span className='flex size-10 items-center justify-center rounded-full bg-primary font-mono text-sm text-primary-foreground'>
                  {index + 1}
                </span>
                <span className='h-px flex-1 bg-primary/40' />
                <span className='size-2 rounded-full border border-primary' />
              </div>
              <Typography variant='h3' className='text-lg'>
                {step.title}
              </Typography>
              <Typography className='text-sm text-muted-foreground'>
                {step.description}
              </Typography>
            </li>
          ))}
        </ol>
      </div>
    </section>
  )
}
