import { cn } from '@rozumari/ui/lib/utils'

/** Decorative circuit traces. Colour comes from `currentColor`. */
export function Circuit({ className }: Readonly<{ className?: string }>) {
  return (
    <svg
      viewBox='0 0 160 120'
      fill='none'
      stroke='currentColor'
      strokeWidth='1.25'
      className={cn('pointer-events-none', className)}
      aria-hidden='true'
    >
      <path d='M160 16H112L98 30H56M160 36H124L106 54H82M160 56H134L118 72V92L104 106H70M160 80H144V120M104 0V10L90 24H42' />
      <circle cx='52' cy='30' r='4' />
      <circle cx='78' cy='54' r='4' />
      <circle cx='66' cy='106' r='4' />
      <circle cx='38' cy='24' r='4' />
    </svg>
  )
}
