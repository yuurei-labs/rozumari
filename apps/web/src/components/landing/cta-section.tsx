// oxlint-disable jsx-a11y/control-has-associated-label

import { Button } from '@rozumari/ui/components/button'
import {
  ArrowRightIcon,
  DownloadIcon,
  GithubIcon,
} from '@rozumari/ui/components/icons'
import { Typography } from '@rozumari/ui/components/typography'
import { Link } from 'react-router'

import { env } from '@/lib/env'

import { Circuit } from './circuit'
import { MOBILE_RELEASES_URL, REPOSITORY_URL } from './links'

export function CtaSection() {
  return (
    <section id='cta' className='container px-6 pb-20 lg:px-8 lg:pb-28'>
      <div className='relative space-y-5 overflow-hidden rounded-3xl bg-primary px-6 py-14 text-primary-foreground sm:px-12'>
        <Circuit className='absolute top-0 right-0 hidden w-64 opacity-40 md:block' />

        <Typography variant='h2' className='max-w-xl text-3xl sm:text-4xl'>
          Try {env.VITE_APP_NAME}
        </Typography>
        <Typography className='max-w-xl'>
          Sign in to manage a pill box, get the Android app, or read the source.
        </Typography>

        <div className='flex flex-col gap-3 sm:flex-row'>
          <Button
            size='lg'
            variant='secondary'
            nativeButton={false}
            render={<Link to='/login' />}
          >
            Get started <ArrowRightIcon data-icon='inline-end' />
          </Button>
          <Button
            size='lg'
            variant='secondary'
            nativeButton={false}
            render={
              <a
                href={MOBILE_RELEASES_URL}
                target='_blank'
                rel='noopener noreferrer'
              />
            }
          >
            Download for Android <DownloadIcon data-icon='inline-end' />
          </Button>
          <Button
            size='lg'
            variant='secondary'
            nativeButton={false}
            render={
              <a
                href={REPOSITORY_URL}
                target='_blank'
                rel='noopener noreferrer'
              />
            }
          >
            <GithubIcon data-icon='inline-start' /> GitHub
          </Button>
        </div>
      </div>
    </section>
  )
}
