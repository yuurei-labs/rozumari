import type { ShowDeviceDto } from '@rozumari/contract/device/dto/show-device.dto'
import type { DeviceId } from '@rozumari/contract/device/schemas/device.schema'
import type { QueryObserverResult } from '@tanstack/react-query'

import { toast } from '@rozumari/ui/components/toast'
import { useQuery } from '@tanstack/react-query'
import * as React from 'react'

import { useRuntime } from '@/hooks/use-runtime'
import { getApiUrl } from '@/lib/utils'

type PillBoxContextValue = {
  ws: WebSocket | null
  wsConnected: boolean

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
  const [wsConnected, setWsConnected] = React.useState(false)

  React.useEffect(() => {
    if (isLoading) return

    let socket: WebSocket | null = null
    let reconnectTimer: ReturnType<typeof setTimeout> | undefined
    let pingInterval: ReturnType<typeof setInterval> | undefined
    let pongTimeout: ReturnType<typeof setTimeout> | undefined

    let retryDelay = 1000
    let disposed = false

    const clearHeartbeat = () => {
      clearInterval(pingInterval)
      clearTimeout(pongTimeout)

      pingInterval = undefined
      pongTimeout = undefined
    }

    const connect = () => {
      if (disposed) return

      socket = new WebSocket(
        `${getApiUrl().replace('http', 'ws')}/ws?topic=${id}`
      )

      const currentSocket = socket

      currentSocket.addEventListener('open', () => {
        if (disposed || socket !== currentSocket) return

        console.log('Subscribed to topic', id)

        retryDelay = 1000
        setWsConnected(true)
        setWs(currentSocket)

        clearHeartbeat()

        pingInterval = setInterval(() => {
          if (currentSocket.readyState !== WebSocket.OPEN) return

          try {
            currentSocket.send(JSON.stringify({ action: 'ping' }))

            clearTimeout(pongTimeout)

            pongTimeout = setTimeout(() => {
              console.warn('WebSocket pong timeout. Reconnecting...')
              currentSocket.close()
            }, 5000)
          } catch (error) {
            console.error('WebSocket ping failed:', error)
            currentSocket.close()
          }
        }, 15_000)
      })

      currentSocket.addEventListener('message', (event) => {
        if (disposed || socket !== currentSocket) return

        try {
          const _data = JSON.parse(event.data) as {
            action: string
            payload?: {
              type: 'info' | 'success' | 'error'
              content: string
            }
          }

          if (_data.action === 'pong') {
            clearTimeout(pongTimeout)
            pongTimeout = undefined
            return
          }

          if (_data.action === 'message' && _data.payload) {
            toast[_data.payload.type](_data.payload.content)
          }
        } catch (error) {
          console.error('Invalid WebSocket message:', error)
        }
      })

      currentSocket.addEventListener('close', () => {
        if (socket !== currentSocket) return

        clearHeartbeat()

        setWsConnected(false)
        setWs(null)

        if (disposed) return

        console.log(`WebSocket disconnected. Retry in ${retryDelay}ms`)

        reconnectTimer = setTimeout(connect, retryDelay)
        retryDelay = Math.min(retryDelay * 2, 30_000)
      })

      currentSocket.addEventListener('error', (error) => {
        console.error('WebSocket error:', error)
      })
    }

    connect()

    return () => {
      disposed = true

      clearTimeout(reconnectTimer)
      clearHeartbeat()

      socket?.close()

      setWs(null)
      setWsConnected(false)
    }
  }, [id, isLoading])

  const memoizedValue = React.useMemo(
    () => ({
      ws,
      wsConnected,

      device: data?.device,
      timestamp: data?.timestamp,

      isLoading,
      refetch,
      isRefetching,
    }),
    [ws, wsConnected, data, isLoading, refetch, isRefetching]
  ) as PillBoxContextValue

  return <PillBoxContext value={memoizedValue}>{children}</PillBoxContext>
}

export { PillBoxProvider, usePillBox }
