import fastf1


class FastF1Service:
    @staticmethod
    def get_session(year: str, grand_prix: str, session_identifier: str):
        if year.isnumeric():
            year = int(year)
        if grand_prix.isnumeric():
            grand_prix = int(grand_prix)

        session = fastf1.get_session(year, grand_prix, session_identifier)

        return session

    @staticmethod
    def get_loaded_session(year: str, grand_prix: str, session_identifier):
        if year.isnumeric():
            year = int(year)
        if grand_prix.isnumeric():
            grand_prix = int(grand_prix)

        session = fastf1.get_session(year, grand_prix, session_identifier)

        session.load()

        return session

    @staticmethod
    def get_event(year: str, round_identifier: str):
        print(f"Year: {year}, Round: {round_identifier}")

        if year.isnumeric():
            year = int(year)
        if round_identifier.isnumeric():
            round_identifier = int(round_identifier)

        event = fastf1.get_event(year, round_identifier)

        return event

    @staticmethod
    def get_event_schedule(year: str):
        year = int(year)
        event_schedule = fastf1.get_event_schedule(year)

        return event_schedule
