import type { CompartmentSchema } from '@rozumari/contract/device/schemas/compartment.schema'
import type { DeviceId } from '@rozumari/contract/device/schemas/device.schema'

import { Button } from '@rozumari/ui/components/button'
import { ButtonGroup } from '@rozumari/ui/components/button-group'
import { BoxIcon, TrashIcon } from '@rozumari/ui/components/icons'

import { usePillBox } from '@/routes/dashboard/pill-boxes/_components/_context'
import { DropPillButton } from '@/routes/dashboard/pill-boxes/_components/drop-pill-button'

export const CommandButtons: React.FC<{
  id: DeviceId
  compartments: readonly CompartmentSchema[]
}> = ({ id, compartments }) => {
  const { ws, wsConnected } = usePillBox()

  const sendCommand = (action: 'toggle_box' | 'toggle_discard') => {
    if (ws?.readyState !== WebSocket.OPEN) return
    ws.send(JSON.stringify({ action }))
  }

  return (
    <ButtonGroup className='shrink-0'>
      <Button
        variant='outline'
        disabled={!wsConnected}
        onClick={() => sendCommand('toggle_box')}
      >
        <BoxIcon data-icon='inline-start' /> Toggle box
      </Button>

      <Button
        variant='outline'
        disabled={!wsConnected}
        onClick={() => sendCommand('toggle_discard')}
      >
        <TrashIcon data-icon='inline-start' /> Toggle discard
      </Button>

      <DropPillButton id={id} compartments={compartments} />
    </ButtonGroup>
  )
}
