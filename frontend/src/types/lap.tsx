export type Lap = {
  id: number
  is_pit_lap: boolean | null
  lap_number: number
  lap_time: string | null
  sector_1: string | null
  is_sector_1_fastest: boolean | null
  sector_2: string | null
  is_sector_2_fastest: boolean | null
  sector_3: string | null
  is_sector_3_fastest: boolean | null
  session_id: number
  tyre_compound: string | null
  tyre_life: string | null
  is_fresh_tyre: boolean | null
}
