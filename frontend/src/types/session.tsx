import type { Event } from "./event"
import type { Driver } from "./driver"
import type { Lap } from "./lap"

export type SessionResult = {
  id: number
  position: number | null
  status: string | null
  gap_to_leader: string | null
  total_time: string | null
  qualifying_1: string | null
  qualifying_2: string | null
  qualifying_3: string | null
  session_id: number
  driver: Driver
  best_lap: Lap | null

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
