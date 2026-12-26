import { Button } from '@rozumari/ui/components/button'
import { Icon } from '@rozumari/ui/components/icons'
import { Typography } from '@rozumari/ui/components/typography'
import { useTranslation } from 'react-i18next'
import { View } from 'react-native'

import { usePillBox } from '@/components/pill-boxes/_context'

const COMMANDS = ['toggle_box', 'toggle_discard', 'sync_schedule'] as const
const COMMAND_ICONS = {
  toggle_box: 'Box',
  toggle_discard: 'Trash',
  sync_schedule: 'RefreshCw',
} as const

export const CommandButtons: React.FC = () => {
  const { t } = useTranslation('pill-box')
  const { ws, wsConnected } = usePillBox()

  const sendCommand = (action: (typeof COMMANDS)[number]) => {
    if (ws?.readyState !== WebSocket.OPEN) {
      console.warn('WebSocket is not connected')
      return
    }

    ws.send(JSON.stringify({ action }))
  }

  return (
    <View className='flex-row gap-2'>
      {COMMANDS.map((action) => (
        <Button
          key={action}
          className='min-w-0 flex-1 px-1'
          size='sm'
          variant='outline'
          disabled={!wsConnected}
          onPress={() => sendCommand(action)}
        >
          <Icon
            name={COMMAND_ICONS[action]}
            className='size-3.5'
            data-icon='inline-start'
          />
          <Typography className='text-xs'>
            {t(`details.commands.${action}`)}
          </Typography>
        </Button>
      ))}
    </View>
  )
}
