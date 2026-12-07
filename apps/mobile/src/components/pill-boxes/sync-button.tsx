import { Button } from '@rozumari/ui/components/button'
import { useTranslation } from 'react-i18next'

import { usePillBox } from '@/components/pill-boxes/_context'

export const SyncButton: React.FC = () => {
  const { t } = useTranslation('pill-box')
  const { ws } = usePillBox()

  return (
    <Button
      size='sm'
      variant='outline'
      onPress={() => {
        if (ws?.readyState !== WebSocket.OPEN)
          return console.warn('WebSocket is not connected')
        return ws.send(JSON.stringify({ action: 'sync_schedule' }))
      }}
    >
      {t('details.sync.title')}
    </Button>
  )
}
