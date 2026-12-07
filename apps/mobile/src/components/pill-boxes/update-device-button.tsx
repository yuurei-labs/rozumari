import { UpdateDeviceDto } from '@rozumari/contract/device/dto/update-device.dto'
import {
  BottomSheet,
  BottomSheetContent,
  BottomSheetDescription,
  BottomSheetFooter,
  BottomSheetHeader,
  BottomSheetTitle,
  BottomSheetTrigger,
} from '@rozumari/ui/components/bottom-sheet'
import { Button } from '@rozumari/ui/components/button'
import {
  Field,
  FieldError,
  FieldLabel,
  FieldSet,
} from '@rozumari/ui/components/field'
import { Icon } from '@rozumari/ui/components/icons'
import { Input } from '@rozumari/ui/components/input'
import { toast } from '@rozumari/ui/components/toast'
import { FormBuilder } from '@rozumari/ui/lib/form-builder'
import * as React from 'react'
import { useTranslation } from 'react-i18next'

import { usePillBox } from '@/components/pill-boxes/_context'
import { useRuntime } from '@/hooks/use-runtime'

const updateDeviceForm = FormBuilder.empty
  .add('name', UpdateDeviceDto.Input.fields.name)
  .add('position', UpdateDeviceDto.Input.fields.position)
  .make()

function SaveDeviceFormSubmit({
  setIsOpen,
}: Readonly<{ setIsOpen: (isOpen: boolean) => void }>) {
  const isPending = updateDeviceForm.useValue((s) => s.isPending)
  const { t } = useTranslation(['common', 'pill-box'])

  const { api } = useRuntime()
  const { ws, isLoading, device, refetch } = usePillBox()
  if (isLoading) return

  const handleSubmit = updateDeviceForm.useSubmit(
    (payload) =>
      api.device.update.mutateEffect({ params: { id: device.id }, payload }),
    {
      onSuccess: async () => {
        const { data } = await refetch()
        if (ws?.readyState === WebSocket.OPEN && data?.device) {
          ws.send(
            JSON.stringify({
              action: 'sync_info',
              payload: {
                name: data.device.name,
                position: data.device.position,
              },
            })
          )
        }

        setIsOpen(false)
        toast.success(t('pill-box:details.device.update.messages.success'))
      },
      onError: (error) =>
        toast.error(
          t('pill-box:details.device.update.messages.error'),
          error.message
        ),
    }
  )

  return (
    <Button onPress={() => handleSubmit()} disabled={isPending}>
      {isPending ? t('saving') : t('save_changes')}
    </Button>
  )
}

export function UpdateDeviceButton() {
  const { t } = useTranslation('pill-box')
  const { isLoading, device, timestamp } = usePillBox()
  const [isOpen, setIsOpen] = React.useState(false)
  if (isLoading) return

  return (
    <BottomSheet snapPoints={[0.67, 1]} open={isOpen} onOpenChange={setIsOpen}>
      <BottomSheetTrigger size='sm' variant='ghost'>
        <Icon name='Pencil' className='text-muted-foreground' />
      </BottomSheetTrigger>

      <updateDeviceForm.Provider
        key={timestamp.toString()}
        defaultValues={device}
      >
        <BottomSheetContent>
          <BottomSheetHeader>
            <BottomSheetTitle>
              {t('details.device.update.title')}
            </BottomSheetTitle>
            <BottomSheetDescription>
              {t('details.device.update.description')}
            </BottomSheetDescription>
          </BottomSheetHeader>

          <FieldSet className='p-4'>
            <updateDeviceForm.Field
              name='name'
              render={({ field, meta, helpers: { handleChange } }) => (
                <Field>
                  <FieldLabel>{t('details.device.name')}</FieldLabel>
                  <Input
                    {...field}
                    value={field.value ?? ''}
                    placeholder={t('details.device.name_placeholder')}
                    onChangeText={handleChange}
                  />
                  <FieldError errors={meta.errors} />
                </Field>
              )}
            />

            <updateDeviceForm.Field
              name='position'
              render={({ field, meta, helpers: { handleChange } }) => (
                <Field>
                  <FieldLabel>{t('details.device.position')}</FieldLabel>
                  <Input
                    {...field}
                    value={field.value ?? ''}
                    placeholder={t('details.device.position_placeholder')}
                    onChangeText={handleChange}
                  />

                  <FieldError errors={meta.errors} />
                </Field>
              )}
            />
          </FieldSet>

          <BottomSheetFooter>
            <SaveDeviceFormSubmit setIsOpen={setIsOpen} />
          </BottomSheetFooter>
        </BottomSheetContent>
      </updateDeviceForm.Provider>
    </BottomSheet>
  )
}
