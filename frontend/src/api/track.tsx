import api from "./axios";
import type { TrackInfoData } from "../types/track";

export async function getTrackDetails(
  year: string,
  slug: string,
  location?: string
): Promise<TrackInfoData | null> {
  try {
    const response = await api.post("/track/details", {
      year,
      slug,
      location,
    });
    return response.data;
  } catch (err) {
    console.error(err);
    return null;
  }
}
