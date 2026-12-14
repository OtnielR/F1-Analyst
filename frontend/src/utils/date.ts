export function getCurrentDate(): string {
    const date = new Date()

    const dayName = getDayName(date)
    const dayNumber = date.getDate()
    const monthName = getMonthName(date)
    const yearNumber = date.getFullYear()

    const result = `${dayName}, ${dayNumber} ${monthName} ${yearNumber}`

    return result

}
export function convertRaceDate(dateString: string): string {
    const date = new Date(dateString)

    const dayNumber = date.getDate()
    const monthName = getMonthName(date)
    const yearNumber = date.getFullYear()

    const result = `${dayNumber} ${monthName} ${yearNumber}`

    return result
}

export function convertSessionDate(dateString: string): string {
    const date = new Date(dateString)

    // const dayName = getDayName(date)
    const dayNumber = date.getDate()
    const monthName = getMonthName(date)
    const yearNumber = date.getFullYear()
    const hourNumber = date.getHours()
    const minuteNumber = date.getMinutes()

    if (minuteNumber === 0) {
        return `${hourNumber}:00, ${dayNumber} ${monthName} ${yearNumber}`
    } else {

        return `${hourNumber}:${minuteNumber}, ${dayNumber} ${monthName} ${yearNumber}`
    }


}

export function getCurrentYear(): string {
    const date: Date = new Date()

    const fullYear: string = String(date.getFullYear())

    return fullYear
}

function getDayName(date: Date, locale = 'en-US'): string {
    const formatter = new Intl.DateTimeFormat(locale, { weekday: 'long' });
    return formatter.format(date);
}

function getMonthName(date: Date, locale = "en-US"): string {
    const formatter = new Intl.DateTimeFormat(locale, { month: 'short' })
    return formatter.format(date)
}
