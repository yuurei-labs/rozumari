import { Circuit } from './circuit'
import { SectionHeading } from './section-heading'

const specs = [
  ['Controller', 'Raspberry Pi Pico 2 W running MicroPython'],
  ['Mechanism', '4 × MG90S servo and 2 × 28BYJ-48 stepper motors'],
  ['Sensing', '2 × infrared obstacle sensors'],
  ['Interface', '1.8″ ST7735 screen, buzzer and button'],
  ['Power', '4 × 18650 cells in two UPS modules'],
  ['Software', 'Bun, Effect, PostgreSQL, React and React Native'],
]

export function HardwareSection() {
  return (
    <section id='hardware' className='border-y bg-muted/40'>
      <div className='container grid gap-12 px-6 py-20 lg:grid-cols-2 lg:px-8 lg:py-28'>
        <div className='space-y-8'>
          <SectionHeading
            eyebrow='Under the hood'
            title='Hardware and software, designed together.'
            description='A custom two-layer PCB connects the controller to the motors and sensors.'
          />
          <Circuit className='hidden w-56 text-primary lg:block dark:text-chart-4' />
        </div>

        <dl className='divide-y self-center rounded-2xl border bg-card px-6'>
          {specs.map(([term, detail]) => (
            <div key={term} className='grid gap-1 py-4 sm:grid-cols-[9rem_1fr]'>
              <dt className='font-mono text-xs text-muted-foreground uppercase'>
                {term}
              </dt>
              <dd className='text-sm font-medium'>{detail}</dd>
            </div>
          ))}
        </dl>
      </div>
    </section>
  )
}
