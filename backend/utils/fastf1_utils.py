class FastF1Utils:
    @staticmethod
    def get_total_event(event_schedule):
        result = 0

        for value in event_schedule["RoundNumber"]:
            result = value

        return result

    @staticmethod
    def convert_session_name_into_abbreviation(session_name: str) -> str:
        result: str = ""

        if session_name == "Practice 1":
            result = "FP1"
        elif session_name == "Practice 2":
            result = "FP2"
        elif session_name == "Practice 3":
            result = "FP3"
        elif session_name == "Sprint":
            result = "S"
        elif session_name == "Race":
            result = "R"
        elif session_name == "Sprint Qualifying":
            result = "SQ"
        elif session_name == "Qualifying":
            result = "Q"

        return result
