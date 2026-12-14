import api from "./axios";

export async function getSeason(year: string) {
  try {
    const response = await api.post("/season/details", {
      year: year
    })

    const data = response.data

    return data

  } catch (err) {
    console.error(err)
    return false
  }

}
