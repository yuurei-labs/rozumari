import { Badge } from '@rozumari/ui/components/badge'
import { Typography } from '@rozumari/ui/components/typography'
import { useTranslation } from 'react-i18next'
import { View } from 'react-native'

interface Failure {
  slot: string
  medicine: string
  quantity: number
}

interface FailurePayload {
  required_failures?: Failure[]
  optional_failures?: Failure[]
  taken_failures?: number
  [key: string]: unknown
}

const FailureList: React.FC<{
  items: Failure[]
  title: string
  variant: 'destructive' | 'warning'
}> = ({ title, items, variant }) => {
  const { t } = useTranslation()

  return (
    <View className='gap-2'>
      <Typography
        className={`text-xs font-bold ${variant === 'destructive' ? 'text-destructive' : 'text-warning'}`}
      >
        {title} ({items.length})
      </Typography>
      <View className='gap-2'>
        {items.map((item, index) => (
          <View
            key={`${item.slot}-${index}`}
            className='flex-row items-center justify-between rounded-md border border-border/50 bg-background p-2.5'
          >
            <View className='flex-1 gap-0.5'>
              <Typography className='text-sm font-semibold text-foreground'>
                {item.medicine ?? `${t('slot')} ${item.slot}`}
              </Typography>
              {item.medicine && (
                <Typography className='text-xs text-muted-foreground'>
                  {t('slot')}: {item.slot}
                </Typography>
              )}
            </View>
            <Badge variant='outline'>
              <Typography className='text-xs font-medium'>
                x{item.quantity}
              </Typography>
            </Badge>
          </View>
        ))}
      </View>
    </View>
  )
}

export function PayloadView(props: { payload: Record<string, unknown> }) {
  const { t } = useTranslation('notification')

  const {
    required_failures = [],
    optional_failures = [],
    taken_failures = 0,
  } = (props.payload ?? {}) as FailurePayload

  const failureGroups = [
    {
      key: 'required',
      title: t('required'),
      items: required_failures,
      variant: 'destructive' as const,
    },
    {
      key: 'optional',
      title: t('optional'),
      items: optional_failures,
      variant: 'warning' as const,
    },
  ].filter((group) => group.items.length > 0)

  if (failureGroups.length === 0 && taken_failures <= 0) return null

  return (
    <View className='gap-4'>
      {failureGroups.map((group) => (
        <FailureList
          key={group.key}
          items={group.items}
          title={group.title}
          variant={group.variant}
        />
      ))}
      {taken_failures > 0 && (
        <Typography className='text-xs font-bold text-destructive'>
          {t('taken')} ({taken_failures})
        </Typography>
      )}
    </View>
  )
}
