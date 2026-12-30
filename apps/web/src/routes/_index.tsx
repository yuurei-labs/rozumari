import { CtaSection } from '@/components/landing/cta-section'
import { FeaturesSection } from '@/components/landing/features-section'
import { HardwareSection } from '@/components/landing/hardware-section'
import { LandingHeader } from '@/components/landing/header'
import { HeroSection } from '@/components/landing/hero-section'
import { HowItWorkSection } from '@/components/landing/how-it-work-section'
import { TeamSection } from '@/components/landing/team-section'
import { env } from '@/lib/env'
import { createMetadata } from '@/lib/metadata'

import type { Route } from './+types/_index'

export const meta: Route.MetaFunction = () =>
  createMetadata({
    title: 'Smart medication box for everyday care',
  })

export default function IndexPage() {
  return (
    <>
      <LandingHeader />

      <main className='min-h-dvh overflow-hidden'>
        <HeroSection />
        <HowItWorkSection />
        <FeaturesSection />
        <HardwareSection />
        <TeamSection />
        <CtaSection />
      </main>

      <footer className='border-t'>
        <div className='container flex flex-col gap-4 px-6 py-7 text-sm text-muted-foreground sm:flex-row sm:items-center sm:justify-between lg:px-8'>
          <p className='font-semibold text-foreground'>
            {/* oxlint-disable-next-line react/purity */}@
            {new Date().getFullYear()} {env.VITE_APP_NAME}. All rights reserved.
          </p>
          <p>Medication Box Supporting the Elderly and Patients</p>
        </div>
      </footer>
    </>
  )
}
