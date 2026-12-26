import type { DeviceId } from '@rozumari/contract/device/schemas/device.schema'

import { Typography } from '@rozumari/ui/components/typography'
import { useLocalSearchParams } from 'expo-router'
import { useTranslation } from 'react-i18next'
import { FlatList, View } from 'react-native'

import { RefreshControl } from '@/components/native'
import { PillBoxProvider, usePillBox } from '@/components/pill-boxes/_context'
import { CommandButtons } from '@/components/pill-boxes/command-buttons'
import { CompartmentCard } from '@/components/pill-boxes/compartment-card'
import { DropButton } from '@/components/pill-boxes/drop-button'
import { PillBoxDetailsHeader } from '@/components/pill-boxes/header'

export default function TabsPillBoxesDetailsScreen() {
  const { id } = useLocalSearchParams<{ id: DeviceId }>()

  return (
    <PillBoxProvider id={id}>
      <TabsPillBoxesDetailsScreenContent />
    </PillBoxProvider>
  )
}

function TabsPillBoxesDetailsScreenContent() {
  const { t } = useTranslation('pill-box')
  const { device, isLoading, isRefetching, refetch } = usePillBox()

  if (isLoading || !device)
    return (
      <View className='flex-1 items-center justify-center p-4'>
        <Typography className='text-muted-foreground'>
          {t('details.loading')}
        </Typography>
      </View>
    )

  return (
    <FlatList
      contentContainerClassName='p-4 gap-3'
      columnWrapperClassName='flex-1 gap-3'

      data={device.compartments}
      keyExtractor={(comp) => comp.position}
      renderItem={({ item }) => <CompartmentCard compartment={item} />}
      numColumns={2}

      ListHeaderComponent={
        <>
          <PillBoxDetailsHeader />

          <CommandButtons />

          <View className='flex-row items-center gap-2 pt-4'>
            <Typography className='flex-1 font-semibold'>
              {t('details.compartment_list', {
                count: device.compartments.length,
              })}
            </Typography>

            <DropButton />
          </View>
        </>
      }

      refreshControl={
        <RefreshControl
          refreshing={isRefetching}
          onRefresh={refetch as never}
        />
      }
    />
  )
}
