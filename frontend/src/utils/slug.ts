import type { Event } from "../types/event";

export function slugifyEventName(name: string): string {
  return name
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

export function getEventSlug(
  event: Pick<Event, "slug" | "event_name" | "round_number">
): string {
  if (event.slug) {
    return event.slug;
  }
  const fromName = event.event_name ? slugifyEventName(event.event_name) : "";
  return fromName || event.round_number;
}
