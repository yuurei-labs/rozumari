import type { ShowDeviceDto } from '@rozumari/contract/device/dto/show-device.dto'
import type { DeviceId } from '@rozumari/contract/device/schemas/device.schema'
import type { QueryObserverResult } from '@tanstack/react-query'

import { toast } from '@rozumari/ui/components/toast'
import { useQuery } from '@tanstack/react-query'
import * as React from 'react'

import { useRuntime } from '@/hooks/use-runtime'
import { getBaseUrl } from '@/lib/utils'

type PillBoxContextValue = {
  ws: WebSocket | null

  refetch: () => Promise<
    QueryObserverResult<{ device: ShowDeviceDto.Output } | undefined>
  >
  isRefetching: boolean
} & (
  | {
      isLoading: true
      device: ShowDeviceDto.Output | undefined
      timestamp: Date | undefined
    }
  | {
      isLoading: false
      device: ShowDeviceDto.Output
      timestamp: Date
    }
)

const PillBoxContext = React.createContext<PillBoxContextValue | null>(null)

const usePillBox = () => {
  const ctx = React.use(PillBoxContext)
  if (ctx === null)
    throw new Error('usePillBox must be used within a PillBoxProvider')
  return ctx
}

function PillBoxProvider({
  id,
  children,
}: Readonly<{ id: DeviceId; children: React.ReactNode }>) {
  const { api } = useRuntime()
  const { data, isLoading, refetch, isRefetching } = useQuery({
    ...api.device.show.queryOptions({ params: { id } }),
    select: (res) => ({ device: res.data, timestamp: res.timestamp }),
  })

  const [ws, setWs] = React.useState<WebSocket | null>(null)
  React.useEffect(() => {
    if (isLoading) return

    const socket = new WebSocket(
      `${getBaseUrl().replace('http', 'ws')}/ws?topic=${id}`
    )

    socket.addEventListener('message', (event) => {
      const message = JSON.parse(event.data) as {
        type: 'info' | 'success' | 'error'
        content: string
      }
      toast[message.type](message.content)
    })

    // oxlint-disable-next-line react/set-state-in-effect
    setWs(socket)
    return () => socket.close()
  }, [id, isLoading])

  const memoizedValue = React.useMemo(
    () => ({
      ws,

      device: data?.device,
      timestamp: data?.timestamp,

      isLoading,
      refetch,
      isRefetching,
    }),
    [ws, data, isLoading, refetch, isRefetching]
  ) as PillBoxContextValue

  return <PillBoxContext value={memoizedValue}>{children}</PillBoxContext>
}

export { PillBoxProvider, usePillBox }
