import { ScheduleInvalid } from '@rozumari/contract/schedule/schemas/schedule.error'
import * as DateTime from 'effect/DateTime'
import * as Effect from 'effect/Effect'

import { expandDateRange } from '@/modules/schedule/domain/utils/expand-date-range'

export const validateAndExpandScheduleDates = Effect.fn(
  function* validateAndExpandScheduleDates(
    now: DateTime.Zoned,
    data: {
      startDate: string
      endDate: string
      time: string
      daysOfWeek: readonly number[]
    }
  ) {
    const timeZone = yield* DateTime.CurrentTimeZone

    const startDate = DateTime.makeZoned(`${data.startDate}T${data.time}`, {
      timeZone,
      adjustForTimeZone: true,
    })
    const endDate = DateTime.makeZoned(`${data.endDate}T${data.time}`, {
      timeZone,
      adjustForTimeZone: true,
    })

    if (startDate._tag === 'None' || endDate._tag === 'None')
      return yield* Effect.fail(
        new ScheduleInvalid({ message: 'Invalid start or end date' })
      )

    if (
      DateTime.isLessThan(startDate.value, now) ||
      DateTime.isLessThan(endDate.value, now)
    )
      return yield* Effect.fail(
        new ScheduleInvalid({ message: 'Start or end date is in the past' })
      )

    if (DateTime.isLessThan(endDate.value, startDate.value))
      return yield* Effect.fail(
        new ScheduleInvalid({ message: 'Start date is after end date' })
      )

    return data.startDate === data.endDate
      ? [data.startDate]
      : expandDateRange(data.startDate, data.endDate, data.daysOfWeek)
  }
)

export const validateScheduleIsPending = (status: string) => {
  if (status !== 'pending')
    return Effect.fail(
      new ScheduleInvalid({
        message: 'Only pending schedules can be updated',
      })
    )

  return Effect.succeed(null)
}

export const validateTargetDateTime = Effect.fn(
  function* validateTargetDateTime(
    now: DateTime.Zoned,
    data: {
      targetDate: string
      targetTime: string
    }
  ) {
    const target = DateTime.makeZoned(`${data.targetDate}T${data.targetTime}`, {
      timeZone: yield* DateTime.CurrentTimeZone,
      adjustForTimeZone: true,
    })

    if (target._tag === 'None')
      return yield* Effect.fail(
        new ScheduleInvalid({ message: 'Invalid date or time format' })
      )

    if (DateTime.isLessThan(target.value, now))
      return yield* Effect.fail(
        new ScheduleInvalid({
          message: 'Schedule date and time must be in the future',
        })
      )
  }
)
