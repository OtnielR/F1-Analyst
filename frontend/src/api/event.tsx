import api from "./axios";

export async function getEventSchedule(year: String) {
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

export async function getEvent(year: string, roundNumber: string) {
  try {
    const response = await api.post("/event/details", {
      year: year,
      round_number: roundNumber
    })

    const data = response.data

    return data

  } catch (err) {
    console.error(err)
    return false
  }
}
