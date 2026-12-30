import { Typography } from '@rozumari/ui/components/typography'

interface SectionHeadingProps {
  eyebrow: string
  title: string
  description?: string
}

export function SectionHeading({
  eyebrow,
  title,
  description,
}: Readonly<SectionHeadingProps>) {
  return (
    <div className='max-w-2xl space-y-3'>
      <Typography className='font-mono text-xs font-medium tracking-widest text-primary uppercase dark:text-chart-4'>
        {eyebrow}
      </Typography>
      <Typography variant='h2' className='text-3xl sm:text-4xl'>
        {title}
      </Typography>
      {description && (
        <Typography className='text-muted-foreground'>{description}</Typography>
      )}
    </div>
  )
}
