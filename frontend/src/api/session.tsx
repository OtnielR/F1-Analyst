import api from "./axios";

export async function getSessionResults(year: string, round: string, session: string) {
  try {
    const response = await api.post("/session/results", {
      year: year,
      grand_prix: round,
      session_identifier: session
    })

    const data = response.data

    return data

  } catch (err) {
    console.error(err)
    return false
  }

}

export async function getSession(year: string, round: string, session: string) {
  try {
    const response = await api.post("/session/details", {
      year: year,
      grand_prix: round,
      session_identifier: session
    })

    const data = response.data

    return data

  } catch (err) {
    console.error(err)
    return false
  }

}
