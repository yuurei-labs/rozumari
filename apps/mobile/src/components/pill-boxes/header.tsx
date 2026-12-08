import { Badge } from '@rozumari/ui/components/badge'
import {
  Card,
  CardContent,
  CardHeader,
  CardTitle,
} from '@rozumari/ui/components/card'
import { Icon } from '@rozumari/ui/components/icons'
import { Typography } from '@rozumari/ui/components/typography'
import { cn, formatDate } from '@rozumari/ui/lib/utils'
import React from 'react'
import { useTranslation } from 'react-i18next'
import { View } from 'react-native'

import { STATUS_MAPPERS } from '@/app/(tabs)/pill-boxes'
import { usePillBox } from '@/components/pill-boxes/_context'
import { UpdateDeviceButton } from '@/components/pill-boxes/update-device-button'

export function PillBoxDetailsHeader() {
  const { t, i18n } = useTranslation(['common', 'pill-box'])
  const { wsConnected, isLoading, device } = usePillBox()
  if (isLoading) return

  const status = STATUS_MAPPERS[device.status]

  return (
    <Card>
      <CardHeader className='flex-row items-center gap-2 border-b border-border pb-4'>
        <Icon name='Cpu' className='size-5 text-primary' />
        <CardTitle className='flex-1'>
          {device?.name ?? t('pill-box:details.device.unnamed_device')}
        </CardTitle>

        <UpdateDeviceButton />
      </CardHeader>

      <CardContent className='gap-3'>
        <View className='flex-row items-center justify-between gap-1'>
          <Icon name='Info' className='size-3 text-muted-foreground' />
          <Typography className='flex-1 text-sm text-muted-foreground'>
            {t('status')}
          </Typography>
          <Badge variant={status.variant}>
            <Typography className='capitalize'>{t(status.key)}</Typography>
          </Badge>
        </View>

        <View className='flex-row items-center justify-between gap-1'>
          <Icon name='Package' className='size-3 text-muted-foreground' />
          <Typography className='flex-1 text-sm text-muted-foreground'>
            {t('pill-box:details.device.model')}
          </Typography>
          <Typography className='text-sm'>{device.factoryModel}</Typography>
        </View>

        <View className='flex-row items-center justify-between gap-1'>
          <Icon name='MapPin' className='size-3 text-muted-foreground' />
          <Typography className='flex-1 text-sm text-muted-foreground'>
            {t('pill-box:details.device.position')}
          </Typography>
          <Typography className='text-sm font-medium'>
            {device.position ?? t('pill-box:details.device.unknown_position')}
          </Typography>
        </View>

        <View className='flex-row items-center justify-between gap-1'>
          <Icon name='Calendar' className='size-3 text-muted-foreground' />
          <Typography className='flex-1 text-sm text-muted-foreground'>
            {t('pill-box:details.device.activated_at')}
          </Typography>
          <Typography className='text-sm'>
            {device.activatedAt
              ? formatDate(device.activatedAt, {
                  locale: i18n.resolvedLanguage,
                })
              : 'N/A'}
          </Typography>
        </View>

        <View className='flex-row items-center justify-between gap-2'>
          <View className='flex-1 flex-row items-center gap-2'>
            <Icon name='Radio' className='size-3 text-muted-foreground' />
            <Typography className='text-sm text-muted-foreground'>
              WebSocket
            </Typography>
          </View>

          <Badge variant='outline'>
            <Typography
              className={cn(
                'text-xs font-medium',
                wsConnected ? 'text-success' : 'text-destructive'
              )}
            >
              {wsConnected
                ? t('pill-box:details.device.ws_connected')
                : t('pill-box:details.device.ws_disconnected')}
            </Typography>
          </Badge>
        </View>
      </CardContent>
    </Card>
  )
}
