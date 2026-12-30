import { Badge } from '@rozumari/ui/components/badge'
import { Button } from '@rozumari/ui/components/button'
import { ArrowRightIcon, PlayIcon } from '@rozumari/ui/components/icons'
import { Typography } from '@rozumari/ui/components/typography'
import { Link } from 'react-router'

import { env } from '@/lib/env'

import { Circuit } from './circuit'
import { DEMO_URL } from './links'

const highlights = [
  { value: '4', label: 'pill compartments' },
  { value: '2', label: 'infrared checks' },
  { value: 'BLE + Wi-Fi', label: 'setup and sync' },
]

export function HeroSection() {
  return (
    <section
      id='top'
      className='container grid items-center gap-12 px-6 py-16 lg:grid-cols-2 lg:px-8 lg:py-24'
    >
      <div className='space-y-6'>
        <Badge variant='secondary' className='h-7 px-3 py-1'>
          IoT smart medication box
        </Badge>

        <Typography variant='h1' className='text-4xl sm:text-6xl'>
          The right pills, at the{' '}
          <span className='text-primary dark:text-chart-4'>right time.</span>
        </Typography>

        <Typography className='max-w-xl text-lg text-muted-foreground'>
          {env.VITE_APP_NAME} dispenses medication on schedule, reminds the
          person taking it, and lets caregivers follow what happened from the
          web or their phone.
        </Typography>

        <div className='flex flex-col gap-3 sm:flex-row'>
          <Button size='lg' nativeButton={false} render={<Link to='/login' />}>
            Get started <ArrowRightIcon data-icon='inline-end' />
          </Button>
          <Button
            size='lg'
            variant='outline'
            nativeButton={false}
            render={
              // oxlint-disable-next-line jsx-a11y/control-has-associated-label
              <a href={DEMO_URL} target='_blank' rel='noopener noreferrer' />
            }
          >
            <PlayIcon data-icon='inline-start' /> Watch the demo
          </Button>
        </div>

        <dl className='flex flex-wrap gap-x-10 gap-y-4 border-t pt-6'>
          {highlights.map((item) => (
            <div key={item.label} className='flex flex-col-reverse'>
              <dt className='text-sm text-muted-foreground'>{item.label}</dt>
              <dd className='text-2xl font-bold tracking-tight'>
                {item.value}
              </dd>
            </div>
          ))}
        </dl>
      </div>

      <figure className='relative'>
        <Circuit className='absolute -top-10 -right-6 w-48 text-primary dark:text-chart-4' />
        <div className='relative overflow-hidden rounded-3xl border bg-card p-3'>
          <img
            src='/assets/landing/prototype.webp'
            alt={`${env.VITE_APP_NAME} prototype: a blue pill box with four compartments and a small screen`}
            className='aspect-4/3 w-full rounded-2xl object-cover'
            width={673}
            height={505}
          />
          <figcaption className='px-2 pt-3 pb-1 font-mono text-xs text-muted-foreground'>
            Working prototype · 3D-printed enclosure
          </figcaption>
        </div>
      </figure>
    </section>
  )
}
