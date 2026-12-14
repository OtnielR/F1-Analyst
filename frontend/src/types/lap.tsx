export type Lap = {
  id: number
  is_pit_lap: boolean
  lap_number: number
  lap_time: string
  sector_1: string
  is_sector_1_fastest: boolean
  sector_2: string
  is_sector_2_fastest: boolean
  sector_3: string
  is_sector_3_fastest: boolean
  session_id: number
  tyre_compound: string
  tyre_life: string
  is_fresh_tyre: boolean
}
