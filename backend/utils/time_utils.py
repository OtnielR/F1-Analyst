from datetime import timedelta

import pandas as pd


class TimeUtils:
    @staticmethod
    def format_lap_time(lap_time: timedelta):
        if lap_time is None or pd.isna(lap_time):
            return None

        total_ms = int(lap_time.total_seconds() * 1000)
        minutes = total_ms // 60000
        seconds = (total_ms % 60000) // 1000
        millis = total_ms % 1000

        return f"{minutes}:{seconds:02d}.{millis:03d}"

    @staticmethod
    def format_seconds(seconds):
        if seconds is None or pd.isna(seconds):
            return None

        return TimeUtils.format_lap_time(timedelta(seconds=float(seconds)))

    @staticmethod
    def format_duration(seconds):
        if seconds is None or pd.isna(seconds):
            return None

        total_ms = int(round(float(seconds) * 1000))
        hours = total_ms // 3600000
        minutes = (total_ms % 3600000) // 60000
        secs = (total_ms % 60000) // 1000
        millis = total_ms % 1000

        if hours > 0:
            return f"{hours}:{minutes:02d}:{secs:02d}.{millis:03d}"
        return f"{minutes}:{secs:02d}.{millis:03d}"

    @staticmethod
    def format_gap(seconds):
        if seconds is None or pd.isna(seconds):
            return None

        value = float(seconds)
        if value <= 0:
            return "Leader"

        total_ms = int(round(value * 1000))
        hours = total_ms // 3600000
        minutes = (total_ms % 3600000) // 60000
        secs = (total_ms % 60000) // 1000
        millis = total_ms % 1000

        if hours > 0:
            return f"+{hours}:{minutes:02d}:{secs:02d}.{millis:03d}"
        if minutes > 0:
            return f"+{minutes}:{secs:02d}.{millis:03d}"
        return f"+{secs}.{millis:03d}"
