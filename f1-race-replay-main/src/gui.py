import customtkinter as ctk
import fastf1
from datetime import datetime

def create_gui(start_callback):
    """
    Creates and runs the CustomTkinter GUI for user input.

    Args:
        start_callback: The function to call when the "Start Replay" button is pressed.
                        It should accept three arguments: year (int), round_number (int), and playback_speed (float).
    """
    ctk.set_appearance_mode("Dark")  # Modes: "System" (default), "Dark", "Light"
    ctk.set_default_color_theme("blue")  # Themes: "blue" (default), "green", "dark-blue"

    root = ctk.CTk()
    root.title("F1 Race Replay")
    root.geometry("400x350")

    mainframe = ctk.CTkFrame(root, corner_radius=10)
    mainframe.pack(padx=20, pady=20, fill="both", expand=True)

    schedule = None  # To store the fetched schedule

    # --- Widgets ---
    title_label = ctk.CTkLabel(mainframe, text="F1 Race Replay", font=ctk.CTkFont(size=24, weight="bold"))
    
    # Year Selection
    year_label = ctk.CTkLabel(mainframe, text="Season Year")
    current_year = datetime.now().year
    years = [str(y) for y in range(2018, current_year + 1)]
    year_var = ctk.StringVar(value=str(current_year))
    year_combo = ctk.CTkComboBox(mainframe, values=years, variable=year_var, command=lambda _: load_races())

    # Race Selection
    race_label = ctk.CTkLabel(mainframe, text="Select Race")
    race_var = ctk.StringVar()
    race_combo = ctk.CTkComboBox(mainframe, variable=race_var, state="disabled")

    # Playback Speed
    speed_label = ctk.CTkLabel(mainframe, text="Playback Speed: 1.0x")
    playback_speed_var = ctk.DoubleVar(value=1.0)
    
    def update_speed_label(value):
        speed_label.configure(text=f"Playback Speed: {float(value):.1f}x")

    speed_slider = ctk.CTkSlider(mainframe, from_=0.5, to=5.0, variable=playback_speed_var, command=update_speed_label)

    # Status Label
    status_var = ctk.StringVar()
    status_label = ctk.CTkLabel(mainframe, textvariable=status_var, text_color="gray")

    # --- Functions ---
    def load_races():
        nonlocal schedule
        try:
            year = int(year_var.get())
            race_combo.set("")
            race_combo.configure(state="disabled")
            status_var.set(f"Fetching races for {year}...")
            root.update_idletasks()
            
            schedule = fastf1.get_event_schedule(year, include_testing=False)
            race_names = schedule["EventName"].tolist()
            
            race_combo.configure(values=race_names, state="normal")
            if race_names:
                race_combo.set(race_names[0])
            status_var.set(f"Loaded {len(race_names)} races for {year}.")
        except Exception as e:
            status_var.set(f"Error: {e}")
            race_combo.configure(values=[], state="disabled")

    def on_start():
        nonlocal schedule
        try:
            year = int(year_var.get())
            race_name = race_var.get()
            playback_speed = playback_speed_var.get()

            if not race_name or schedule is None:
                status_var.set("Please select a race.")
                return

            # Find the round number from the schedule
            round_number_series = schedule.loc[schedule["EventName"] == race_name, "RoundNumber"]
            if round_number_series.empty:
                status_var.set("Could not find race details. Try reloading.")
                return
            round_number = int(round_number_series.iloc[0])

            status_var.set(f"Loading {year} - {race_name}...")
            root.update_idletasks()
            
            start_callback(year, round_number, playback_speed)
            root.destroy()
        except Exception as e:
            status_var.set(f"Error: {e}")

    start_button = ctk.CTkButton(mainframe, text="Start Replay", command=on_start, font=ctk.CTkFont(size=14, weight="bold"))

    # --- Layout ---
    title_label.pack(pady=(0, 20))
    year_label.pack(pady=(0, 5))
    year_combo.pack(pady=(0, 15), fill="x")
    race_label.pack(pady=(0, 5))
    race_combo.pack(pady=(0, 15), fill="x")
    speed_label.pack(pady=(0,5))
    speed_slider.pack(pady=(0, 20), fill="x")
    start_button.pack(pady=10, fill="x")
    status_label.pack(pady=10)

    # --- Initial Load ---
    root.after(200, load_races) # Automatically load races for the default year
    root.mainloop()

if __name__ == '__main__':
    def my_start_function(year, round_number, speed):
        print(f"Starting replay for Year: {year}, Round: {round_number} at {speed}x speed.")
        
    create_gui(my_start_function)