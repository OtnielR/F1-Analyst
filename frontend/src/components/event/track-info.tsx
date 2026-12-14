import { useState } from "react";
import { Flag, Gauge, MapPin, Repeat, Route, Timer } from "lucide-react";
import { getImage } from "../../api/image";
import type { TrackInfoData } from "../../types/track";

type TrackInfoProps = {
  track: TrackInfoData | null;
  loading?: boolean;
};

export default function TrackInfo({ track, loading = false }: TrackInfoProps) {
  const [imgError, setImgError] = useState(false);

  if (loading) {
    return (
      <div className="bg-white border border-gray-100 shadow-xs rounded-2xl p-5 sm:p-6 animate-pulse flex flex-col gap-4">
        <div className="h-4 w-32 bg-gray-100 rounded" />
        <div className="h-6 w-3/4 bg-gray-100 rounded" />
        <div className="h-44 w-full bg-[#F4F4FB] rounded-xl" />
        <div className="grid grid-cols-2 gap-3">
          <div className="h-16 bg-[#F4F4FB] rounded-xl" />
          <div className="h-16 bg-[#F4F4FB] rounded-xl" />
          <div className="h-16 bg-[#F4F4FB] rounded-xl" />
          <div className="h-16 bg-[#F4F4FB] rounded-xl" />
        </div>
      </div>
    );
  }

  if (!track) {
    return (
      <div className="bg-white border border-gray-100 shadow-xs rounded-2xl p-6 text-sm text-gray-500">
        Track information is not available for this event yet.
      </div>
    );
  }

  const showStaticImage = Boolean(track.layout_image_url) && !imgError;

  const stats = [
    {
      icon: Route,
      label: "Circuit Length",
      value: `${track.length_km} km`,
    },
    {
      icon: Repeat,
      label: "Number of Laps",
      value: `${track.laps}`,
    },
    {
      icon: Flag,
      label: "Race Distance",
      value: `${track.race_distance_km} km`,
    },
    {
      icon: Gauge,
      label: "Turns",
      value: `${track.turns}`,
    },
  ];

  return (
    <section className="bg-white border border-gray-100 shadow-xs rounded-2xl p-5 sm:p-6 flex flex-col gap-5">
      <div className="flex flex-col gap-2">
        <span className="text-xs font-semibold uppercase tracking-wider text-gray-400">
          Track Information
        </span>
        <h2 className="text-lg sm:text-xl font-bold text-gray-900 leading-snug">
          {track.full_track_name}
        </h2>
        <div className="flex flex-wrap items-center gap-2">
          <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-[#F3F0FF] text-[#551FFF]">
            {track.circuit_type}
          </span>
          <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-700">
            {track.direction}
          </span>
          <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-700">
            <MapPin className="w-3 h-3 text-gray-500" />
            Since {track.first_grand_prix}
          </span>
        </div>
      </div>

      <div className="w-full bg-[#F4F4FB] rounded-xl p-4 flex items-center justify-center min-h-[190px]">
        {showStaticImage && track.layout_image_url ? (
          <img
            src={getImage(track.layout_image_url)}
            alt={`${track.full_track_name} layout`}
            className="max-h-44 w-full object-contain"
            onError={() => setImgError(true)}
          />
        ) : track.layout_svg_path ? (
          <svg
            viewBox="0 0 100 100"
            role="img"
            aria-label={`${track.full_track_name} layout`}
            className="w-full max-w-[240px] h-44"
          >
            <path
              d={track.layout_svg_path}
              fill="none"
              stroke="#DDD6FE"
              strokeWidth="6"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <path
              d={track.layout_svg_path}
              fill="none"
              stroke="#551FFF"
              strokeWidth="3"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
        ) : (
          <div className="flex flex-col items-center gap-1.5 text-center text-gray-400">
            <Route className="w-7 h-7" />
            <span className="text-xs font-medium">Track layout unavailable</span>
          </div>
        )}
      </div>

      <div className="grid grid-cols-2 gap-3">
        {stats.map((item) => {
          const Icon = item.icon;
          return (
            <div
              key={item.label}
              className="bg-[#F4F4FB] rounded-xl p-3.5 flex flex-col gap-1"
            >
              <div className="flex items-center gap-1.5 text-gray-500">
                <Icon className="w-3.5 h-3.5 text-[#551FFF] shrink-0" />
                <span className="text-xs font-medium">{item.label}</span>
              </div>
              <p className="text-base sm:text-lg font-bold text-gray-900 tabular-nums">
                {item.value}
              </p>
            </div>
          );
        })}
      </div>

      <div className="border border-gray-100 rounded-xl p-3.5 flex items-center justify-between gap-3">
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-9 h-9 rounded-xl bg-[#F3F0FF] flex items-center justify-center shrink-0">
            <Timer className="w-4 h-4 text-[#551FFF]" />
          </div>
          <div className="min-w-0">
            <p className="text-xs font-medium text-gray-400 uppercase tracking-wider">
              Lap Record
            </p>
            <p className="text-xs sm:text-sm text-gray-600 truncate">
              {track.lap_record
                ? `${track.lap_record.driver} (${track.lap_record.year})`
                : "No race record yet"}
            </p>
          </div>
        </div>
        <p className="text-sm sm:text-base font-bold text-[#551FFF] tabular-nums shrink-0">
          {track.lap_record ? track.lap_record.time : "-"}
        </p>
      </div>
    </section>
  );
}
