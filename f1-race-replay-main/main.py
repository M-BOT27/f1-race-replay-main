from src.f1_data import get_race_telemetry, get_driver_colors, load_race_session, get_driver_info
from src.arcade_replay import run_arcade_replay
from src.gui import create_gui

def main_logic(year, round_number, playback_speed=1):
    """The core logic of the application after getting user input."""
    try:
        session = load_race_session(year, round_number)
        print(f"Loaded session: {session.event['EventName']} - {session.event['RoundNumber']}")

        race_telemetry = get_race_telemetry(session)
        example_lap = session.laps.pick_fastest().get_telemetry()
        drivers = session.drivers
        driver_colors = get_driver_colors(session)
        driver_info = get_driver_info(session)

        run_arcade_replay(
            frames=race_telemetry,
            example_lap=example_lap,
            drivers=drivers,
            playback_speed=playback_speed,
            driver_colors=driver_colors,
            driver_info=driver_info,
            title=f"{session.event['EventName']} - Race"
        )
    except Exception as e:
        print(f"An error occurred: {e}")
        # Optionally, show this error in a GUI popup
        # For now, we just print to console

if __name__ == "__main__":
    def start_replay_callback(year, round_number, playback_speed):
        # This function is called by the GUI when the user clicks "Start"
        print(f"Starting replay for year {year}, round {round_number} at {playback_speed}x speed.")
        main_logic(year, round_number, playback_speed=playback_speed)

    # Launch the GUI, which will then trigger the core logic
    create_gui(start_replay_callback)