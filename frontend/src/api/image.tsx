import api from "./axios"

export function getImage(imagePath: string): string {
  const baseUrl = api.defaults.baseURL

  if (!baseUrl) {
    throw new Error("Api baseurl is not defined")
  }

  const imageUrl = `${baseUrl}${imagePath}`

  return imageUrl
}
