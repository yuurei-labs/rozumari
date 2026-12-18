import { Badge } from '@rozumari/ui/components/badge'
import { buttonVariants } from '@rozumari/ui/components/button'
import {
  Card,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from '@rozumari/ui/components/card'
import {
  AlertCircleIcon,
  AlertTriangleIcon,
  CalendarDaysIcon,
  CheckIcon,
  SmartphoneIcon,
} from '@rozumari/ui/components/icons'
import {
  ItemGroup,
  Item,
  ItemTitle,
  ItemDescription,
  ItemContent,
  ItemActions,
} from '@rozumari/ui/components/item'
import { Typography } from '@rozumari/ui/components/typography'
import { formatDate } from '@rozumari/ui/lib/utils'
import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router'

import { createMetadata } from '@/lib/metadata'
import { api } from '@/lib/runtime'
import { LEVEL_METAS } from '@/routes/dashboard/_components/notification-list'

import type { Route } from './+types/[id]'

export const meta: Route.MetaFunction = ({ params }) =>
  createMetadata({
    title: `Notification ${params.id}`,
    description: `Details for notification ${params.id}`,
    openGraph: {
      url: `/dashboard/notifications/${params.id}`,
    },
  })

interface Failure {
  slot: string
  medicine: string
  quantity: number
  isRequired: boolean
}

export default function NotificationDetailsPage({
  params,
}: Route.ComponentProps) {
  const { data } = useQuery(
    api.notification.show.queryOptions({ params: params as never })
  )

  if (!data?.data) return null

  const notification = data.data
  const levelMeta = LEVEL_METAS[notification.level]

  const payload = notification.payload as {
    required_failures?: Failure[]
    optional_failures?: Failure[]
  }
  const { optional_failures = [], required_failures = [] } = payload

  return (
    <>
      <div className='flex items-start gap-4'>
        <div
          className={`flex size-14 shrink-0 items-center justify-center rounded-2xl ${levelMeta.iconClass}`}
        >
          <levelMeta.icon className='size-7' />
        </div>

        <div className='flex flex-col gap-2'>
          <Typography variant='h2'>{notification.title}</Typography>

          <p className='text-sm text-muted-foreground'>
            Received {formatDate(notification.createdAt, { mode: 'all' })}
          </p>
        </div>
      </div>

      <Card className='mt-4'>
        <CardHeader className='flex flex-col gap-2'>
          <Typography>{notification.body}</Typography>
        </CardHeader>

        <ItemGroup className='px-4'>
          {required_failures.length > 0 && (
            <>
              <div className='flex items-center justify-between gap-2'>
                <AlertCircleIcon className='size-4 text-destructive' />
                <Typography as='span' className='flex-1 text-sm font-medium'>
                  Required failures
                </Typography>
                <Badge variant='destructive'>{required_failures.length}</Badge>
              </div>

              {required_failures.map((f, i) => (
                <Item
                  key={f.slot}
                  variant='outline'
                  size='sm'
                  className={i === 0 ? '-mt-2' : ''}
                >
                  <ItemContent>
                    <ItemTitle>{f.medicine}</ItemTitle>
                    <ItemDescription>Slot {f.slot}</ItemDescription>
                  </ItemContent>
                  <ItemActions>
                    <Badge variant='outline'>×{f.quantity}</Badge>
                  </ItemActions>
                </Item>
              ))}
            </>
          )}

          {optional_failures.length > 0 && (
            <>
              <div className='flex items-center justify-between gap-2'>
                <AlertTriangleIcon className='size-4 text-warning' />
                <Typography as='span' className='flex-1 text-sm font-medium'>
                  Optional failures
                </Typography>
                <Badge variant='secondary'>{optional_failures.length}</Badge>
              </div>

              {optional_failures.map((f, i) => (
                <Item
                  key={f.slot}
                  variant='outline'
                  size='sm'
                  className={i === 0 ? '-mt-2' : ''}
                >
                  <ItemContent>
                    <ItemTitle>{f.medicine}</ItemTitle>
                    <ItemDescription>Slot {f.slot}</ItemDescription>
                  </ItemContent>
                  <ItemActions>
                    <Badge variant='outline'>×{f.quantity}</Badge>
                  </ItemActions>
                </Item>
              ))}
            </>
          )}
        </ItemGroup>

        <CardFooter>
          <CheckIcon className='mr-2 size-4 text-primary' /> Read{' '}
          {notification.readAt ? formatDate(notification.readAt) : 'Not yet'}
        </CardFooter>
      </Card>

      <section className='mt-4 flex flex-col gap-4'>
        <Typography variant='h3'>Related information</Typography>
        <p className='-mt-2 text-sm text-muted-foreground'>
          Context connected to this notification.
        </p>

        <div className='grid gap-3 sm:grid-cols-2'>
          <Card>
            <CardHeader className='flex items-center gap-2'>
              <SmartphoneIcon className='size-4 text-primary' /> Device
            </CardHeader>

            <CardFooter className='justify-between'>
              <span className='font-mono text-sm text-muted-foreground'>
                {notification.deviceId}
              </span>

              <Link
                className={buttonVariants({ variant: 'link' })}
                to={`/dashboard/pill-boxes/${notification.deviceId}`}
              >
                View device <span aria-hidden='true'>↗</span>
              </Link>
            </CardFooter>
          </Card>

          <Card>
            <CardHeader className='flex items-center gap-2'>
              <CalendarDaysIcon className='size-4 text-primary' /> Schedule
            </CardHeader>

            {notification.scheduleId ? (
              <CardFooter className='justify-between'>
                <span className='font-mono text-sm text-muted-foreground'>
                  {notification.scheduleId}
                </span>

                <Link
                  className={buttonVariants({ variant: 'link' })}
                  to={`/dashboard/schedules/${notification.scheduleId}`}
                >
                  View schedule <span aria-hidden='true'>↗</span>
                </Link>
              </CardFooter>
            ) : (
              <CardFooter className='justify-between'>
                <span className='text-sm text-muted-foreground'>
                  No schedule associated
                </span>
              </CardFooter>
            )}
          </Card>
        </div>

        <Card className='flex-row justify-between bg-background px-4'>
          <CardTitle>Notification ID</CardTitle>
          <CardDescription>{notification.id}</CardDescription>
        </Card>
      </section>
    </>
  )
}
