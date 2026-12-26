import type { CompartmentSchema } from '@rozumari/contract/device/schemas/compartment.schema'

import {
  BottomSheet,
  BottomSheetContent,
  BottomSheetDescription,
  BottomSheetFooter,
  BottomSheetHeader,
  BottomSheetTrigger,
} from '@rozumari/ui/components/bottom-sheet'
import { Button } from '@rozumari/ui/components/button'
import { CardDescription, CardTitle } from '@rozumari/ui/components/card'
import { Icon } from '@rozumari/ui/components/icons'
import { Typography } from '@rozumari/ui/components/typography'
import { cn } from '@rozumari/ui/lib/utils'
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { Pressable, View } from 'react-native'

import { usePillBox } from '@/components/pill-boxes/_context'

interface DropItemConfig {
  slot: string
  medicine: string
  quantity: number
}

export const DropButton: React.FC = () => {
  const { t } = useTranslation(['common', 'pill-box'])

  const { ws, device } = usePillBox()
  const [isOpen, setIsOpen] = useState(false)
  const [selectedItems, setSelectedItems] = useState<
    Record<string, DropItemConfig>
  >({})

  const toggleSelectSlot = (compartment: CompartmentSchema) => {
    setSelectedItems((prev) => {
      const next = { ...prev }
      // oxlint-disable-next-line typescript/no-dynamic-delete
      if (next[compartment.position]) delete next[compartment.position]
      else
        next[compartment.position] = {
          slot: compartment.position,
          medicine: compartment.medicine ?? '',
          quantity: 1,
        }
      return next
    })
  }

  const updateQuantity = (slot: string, delta: number, maxQty: number) => {
    setSelectedItems((prev) => {
      const current = prev[slot]
      if (!current) return prev

      const newQty = Math.max(1, Math.min(maxQty, current.quantity + delta))
      return {
        ...prev,
        [slot]: { ...current, quantity: newQty },
      }
    })
  }

  const handleConfirmDrop = () => {
    const payload = Object.values(selectedItems)
    if (payload.length === 0 || ws?.readyState !== WebSocket.OPEN) return

    ws.send(JSON.stringify({ action: 'drop', payload }))

    setSelectedItems({})
    setIsOpen(false)
  }

  const availableCompartments = device?.compartments.filter(
    (c) => c.medicine && c.capacity > 0
  )

  return (
    <BottomSheet open={isOpen} onOpenChange={setIsOpen}>
      <BottomSheetTrigger size='sm' variant='outline'>
        <Icon name='Pill' data-icon='inline-start' />
        {t('pill-box:details.drop.button')}
      </BottomSheetTrigger>

      <BottomSheetContent>
        <BottomSheetHeader>
          <CardTitle>{t('pill-box:details.drop.title')}</CardTitle>
          <CardDescription>
            {t('pill-box:details.drop.description')}
          </CardDescription>
        </BottomSheetHeader>

        <View className='gap-3 p-4'>
          {availableCompartments?.length === 0 ? (
            <BottomSheetDescription>
              {t('pill-box:details.drop.empty')}
            </BottomSheetDescription>
          ) : (
            availableCompartments?.map((item) => {
              const isSelected = !!selectedItems[item.position]
              const currentDropQty = selectedItems[item.position]?.quantity ?? 1

              return (
                <Pressable
                  key={item.position}
                  onPress={() => toggleSelectSlot(item)}
                  className={cn(
                    'flex-row items-center justify-between rounded-lg border p-3',
                    isSelected
                      ? 'border-primary bg-primary/10'
                      : 'border-border bg-card'
                  )}
                >
                  <View className='flex-1 pr-2'>
                    <CardTitle>{item.medicine}</CardTitle>
                    <CardDescription className='capitalize'>
                      {t('slot')}: {item.position} | {t('available')}:{' '}
                      {item.capacity}
                    </CardDescription>
                  </View>

                  {isSelected && (
                    <View
                      className='flex-row items-center gap-2 rounded-lg border border-primary/20'
                      onStartShouldSetResponder={() => true}
                    >
                      <Button
                        size='icon-sm'
                        variant='ghost'
                        className='rounded-r-none border-0 border-r border-primary/20'
                        onPress={() =>
                          updateQuantity(item.position, -1, item.capacity)
                        }
                      >
                        <Icon name='Minus' />
                      </Button>

                      <Typography className='w-6 text-center text-sm font-medium'>
                        {currentDropQty}
                      </Typography>

                      <Button
                        size='icon-sm'
                        variant='ghost'
                        className='rounded-l-none border-0 border-l border-primary/20'
                        onPress={() =>
                          updateQuantity(item.position, 1, item.capacity)
                        }
                      >
                        <Icon name='Plus' />
                      </Button>
                    </View>
                  )}
                </Pressable>
              )
            })
          )}
        </View>

        <BottomSheetFooter>
          <Button
            onPress={handleConfirmDrop}
            disabled={Object.keys(selectedItems).length === 0}
          >
            {t('pill-box:details.drop.actions.submit')}
          </Button>
        </BottomSheetFooter>
      </BottomSheetContent>
    </BottomSheet>
  )
}
