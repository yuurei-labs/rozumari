import { TabsContent } from '@rozumari/ui/components/tabs'

import { Schedules } from '@/routes/dashboard/_components/schedule'
import { usePillBox } from '@/routes/dashboard/pill-boxes/_components/_context'

export const SchedulesTab: React.FC = () => {
  const { device } = usePillBox()
  if (!device) return null

  return (
    <TabsContent value='schedules'>
      <Schedules deviceId={device.id} />
    </TabsContent>
  )
}
