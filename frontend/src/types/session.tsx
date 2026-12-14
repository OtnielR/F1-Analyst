import type { Event } from "./event"
import type { Driver } from "./driver"
import type { Lap } from "./lap"

export type SessionResult = {
  id: number
  position: number
  qualifying_1: string
  qualifying_2: string
  qualifying_3: string
  session_id: number
  driver: Driver
  best_lap: Lap

}

export type Session = {
  id: number
  circuit_photo_url: string
  event_id: number
  grand_prix: string
  session_identifier: string
  session_name: string
  session_date: string
  year: number
  event: Event
}
