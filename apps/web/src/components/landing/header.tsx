import { Button } from '@rozumari/ui/components/button'
import { Link } from 'react-router'

import Logo from '@/assets/favicon.svg'
import { env } from '@/lib/env'

const navigation = [
  { href: '#how-it-works', label: 'How it works' },
  { href: '#features', label: 'Features' },
  { href: '#hardware', label: 'Hardware' },
  { href: '#team', label: 'Team' },
]

export function LandingHeader() {
  return (
    <header className='sticky top-0 z-50 border-b bg-background py-4'>
      <nav
        className='container flex items-center justify-between px-6 lg:px-8'
        aria-label='Main navigation'
      >
        <Link
          to='#top'
          className='flex items-center gap-3'
          aria-label={`${env.VITE_APP_NAME} home`}
        >
          <span className='flex size-9 items-center justify-center rounded-md bg-chart-1'>
            <img src={Logo} alt='' className='size-5' />
          </span>
          <span className='text-lg font-semibold tracking-tight'>
            {env.VITE_APP_NAME}
          </span>
        </Link>

        <div className='hidden items-center gap-8 text-sm text-muted-foreground md:flex'>
          {navigation.map((item) => (
            <Link
              key={item.href}
              to={item.href}
              className='transition-colors hover:text-foreground'
            >
              {item.label}
            </Link>
          ))}
        </div>

        <Button nativeButton={false} render={<Link to='/login' />}>
          Sign in
        </Button>
      </nav>
    </header>
  )
}
