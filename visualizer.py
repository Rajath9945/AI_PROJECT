import tkinter as tk

class MissionariesCannibalsVisualizer:
    def __init__(self, root, M, C, path):
        self.root = root
        self.M = M
        self.C = C
        self.path = path
        self.step_idx = 0

        # Animation parameters
        self.load_unload_time = 600
        self.cross_time = 3000
        self.cross_frames = 60

        # Canvas setup
        self.root.title("Missionaries & Cannibals – Visualization")
        self.canvas = tk.Canvas(root, width=1000, height=520, bg="#a7d8ff")
        self.canvas.pack()

        # Positions
        self.left_dock_x = 230
        self.right_dock_x = 770
        self.boat_y = 340

        self.left_bank_x_start = 40
        self.right_bank_x_start = 780
        self.person_y_bank_M = 380
        self.person_y_bank_C = 420

        # Scene
        self.draw_scene()
        self.label = tk.Label(root, text="Starting Simulation...", font=("Consolas", 16, "bold"), bg="#a7d8ff")
        self.label.place(x=260, y=20)

        # Initialize boat & people
        self.boat = self.canvas.create_text(self.left_dock_x, self.boat_y, text="___🚤___", font=("Consolas", 22))
        self.all_people_emojis = []
        self.current_state = path[0]
        self.create_initial_people()

        # Start animation
        self.root.after(800, self.animate_path)

    def draw_scene(self):
        """Draw static scene: river and banks."""
        self.canvas.create_rectangle(0, 350, 250, 520, fill="#90ee90", outline="")
        self.canvas.create_rectangle(750, 350, 1000, 520, fill="#90ee90", outline="")
        self.canvas.create_rectangle(250, 350, 750, 520, fill="#1e90ff", outline="")
        self.canvas.create_text(120, 495, text="LEFT BANK", font=("Consolas", 14, "bold"))
        self.canvas.create_text(880, 495, text="RIGHT BANK", font=("Consolas", 14, "bold"))
        self.canvas.create_text(500, 495, text="~~~~~ RIVER ~~~~~", font=("Consolas", 12, "italic"), fill="blue")

    def get_bank_coords(self, person_type, bank_side, index):
        """Return pixel coordinates for each person based on type & bank."""
        x_start = self.left_bank_x_start if bank_side == 0 else self.right_bank_x_start
        y = self.person_y_bank_M if person_type == "M" else self.person_y_bank_C
        return round(x_start + index * 35), round(y)

    def create_initial_people(self):
        """Draw all missionaries and cannibals initially on left bank."""
        for i in range(self.M):
            x, y = self.get_bank_coords("M", 0, i)
            lbl = self.canvas.create_text(x, y, text="🧑", font=("Arial", 24))
            self.all_people_emojis.append({"id": lbl, "type": "M", "bank": 0})
        for i in range(self.C):
            x, y = self.get_bank_coords("C", 0, i)
            lbl = self.canvas.create_text(x, y, text="😈", font=("Arial", 24))
            self.all_people_emojis.append({"id": lbl, "type": "C", "bank": 0})

    def redraw_banks(self):
        """Rearrange all people neatly on their current banks."""
        m_left, c_left, m_right, c_right = 0, 0, 0, 0
        for p in self.all_people_emojis:
            if p["bank"] == 0:  # Left bank
                if p["type"] == "M":
                    x, y = self.get_bank_coords("M", 0, m_left)
                    m_left += 1
                else:
                    x, y = self.get_bank_coords("C", 0, c_left)
                    c_left += 1
            elif p["bank"] == 1:  # Right bank
                if p["type"] == "M":
                    x, y = self.get_bank_coords("M", 1, m_right)
                    m_right += 1
                else:
                    x, y = self.get_bank_coords("C", 1, c_right)
                    c_right += 1
            else:
                continue
            self.canvas.coords(p["id"], round(x), round(y))

    def animate_path(self):
        """Handle step-by-step boat crossings."""
        if self.step_idx >= len(self.path) - 1:
            self.label.config(text="✅ GOAL REACHED: Everyone safely crossed!", fg="green")
            self.canvas.create_text(500, 220, text="🎉 Mission Accomplished 🎉",
                                    font=("Consolas", 24, "bold"), fill="green")
            return

        s1 = self.path[self.step_idx]
        s2 = self.path[self.step_idx + 1]
        m1, c1, b1 = s1
        m2, c2, b2 = s2
        moved_m = abs(m1 - m2)
        moved_c = abs(c1 - c2)
        direction = 1 if b2 == 1 else -1

        self.label.config(
            text=f"Step {self.step_idx + 1}: Move {moved_m} Missionary(ies) and {moved_c} Cannibal(s) to the {'Right' if direction == 1 else 'Left'} bank"
        )

        # Select which people to move
        passengers = []
        m_take, c_take = 0, 0
        for p in self.all_people_emojis:
            if p["bank"] == b1:
                if p["type"] == "M" and m_take < moved_m:
                    passengers.append(p)
                    m_take += 1
                elif p["type"] == "C" and c_take < moved_c:
                    passengers.append(p)
                    c_take += 1
            if len(passengers) == moved_m + moved_c:
                break

        self.animate_trip(passengers, b1, b2)

    def animate_trip(self, passengers, from_side, to_side):
        """Smooth animation of boat and passengers."""
        start_x = self.left_dock_x if from_side == 0 else self.right_dock_x
        end_x = self.right_dock_x if to_side == 1 else self.left_dock_x
        dx = (end_x - start_x) / self.cross_frames

        # Place passengers on boat
        spacing = 25
        base_x = start_x - spacing * (len(passengers) - 1) / 2
        for i, p in enumerate(passengers):
            self.canvas.itemconfigure(p["id"], state="normal")
            self.canvas.coords(p["id"], round(base_x + i * spacing), self.boat_y - 30)
            p["bank"] = -1  # temporarily in boat

        def move_frame(frame=0):
            if frame >= self.cross_frames:
                # Snap to exact final position (no float drift)
                bx, _ = self.canvas.coords(self.boat)
                dx_correction = end_x - bx
                self.canvas.move(self.boat, dx_correction, 0)

                final_base_x = end_x - spacing * (len(passengers) - 1) / 2
                for i, p in enumerate(passengers):
                    self.canvas.coords(p["id"], round(final_base_x + i * spacing), self.boat_y - 30)

                # Unload
                for p in passengers:
                    p["bank"] = to_side
                self.redraw_banks()
                self.step_idx += 1
                self.root.after(500, self.animate_path)
                return

            # --- Integer-snapped smooth movement ---
            bx, _ = self.canvas.coords(self.boat)
            target_x = start_x + (frame + 1) * dx
            int_dx = round(target_x - bx)

            self.canvas.move(self.boat, int_dx, 0)
            for p in passengers:
                self.canvas.move(p["id"], int_dx, 0)

            self.root.after(int(self.cross_time / self.cross_frames), lambda: move_frame(frame + 1))

        move_frame()
