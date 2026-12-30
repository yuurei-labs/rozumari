import { Typography } from '@rozumari/ui/components/typography'

import { SectionHeading } from './section-heading'

const members = [
  { name: 'Tran Tien', id: '22653991', role: 'Software' },
  { name: 'Dao Anh Huy', id: '22637811', role: 'Hardware' },
]

export function TeamSection() {
  return (
    <section
      id='team'
      className='container space-y-12 px-6 py-20 lg:px-8 lg:py-28'
    >
      <SectionHeading
        eyebrow='Team'
        title='A graduation thesis from IUH.'
        description='Faculty of Electronics Technology, Industrial University of Ho Chi Minh City. Supervised by M.Sc. Tran Hong Vinh.'
      />

      <ul className='grid gap-4 sm:grid-cols-2'>
        {members.map((member) => (
          <li key={member.id} className='rounded-2xl border bg-card p-6'>
            <Typography className='font-mono text-xs text-muted-foreground uppercase'>
              {member.role}
            </Typography>
            <Typography variant='h3' className='mt-2'>
              {member.name}
            </Typography>
            <Typography className='text-sm text-muted-foreground'>
              {member.id}
            </Typography>
          </li>
        ))}
      </ul>
    </section>
  )
}
