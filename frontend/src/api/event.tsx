import api from "./axios";

export async function getEventSchedule(year: string) {
  try {
    const response = await api.post("/event/schedule", {
      year: year
    })

    const data = response.data

    return data

  } catch (err) {
    console.error(err)
    return false
  }

}

export async function getEvent(year: string, slugOrRound: string) {
  try {
    const response = await api.post("/event/details", {
      year: year,
      slug: slugOrRound
    })

    const data = response.data

    return data

  } catch (err) {
    console.error(err)
    return false
  }
}
