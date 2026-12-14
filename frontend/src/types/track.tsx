export type LapRecord = {
  time: string
  driver: string
  year: number
}

export type TrackInfoData = {
  id: string
  slugs: string[]
  location: string
  country: string
  full_track_name: string
  length_km: number
  laps: number
  race_distance_km: number
  turns: number
  first_grand_prix: number
  circuit_type: string
  direction: string
  lap_record: LapRecord | null
  layout_image_url: string | null
  layout_svg_path: string | null
}
