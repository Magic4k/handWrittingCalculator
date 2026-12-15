import tkinter as tk
from tkinter import colorchooser
from PIL import ImageGrab, Image, ImageTk
import os


class WhiteboardApp:
    def __init__(self):
        self.window = None
        self.canvas = None
        self.last_x, self.last_y = None, None
        self.drawing = False
        self.current_color = 'black'
        self.is_erasing = False
        self.sketch_count = self.get_existing_sketch_count()
        self.eraser_size = 15  # Increased eraser size
        self.eraser_cursor = "circle"  # Custom eraser cursor

    def get_existing_sketch_count(self):
        # Count existing sketches to avoid overwriting
        count = 0
        for file_name in os.listdir('.'):
            if file_name.startswith("Sketch") and file_name.endswith(".png"):
                count += 1
        return count

    def init_board(self):
        # Create a window and a larger canvas
        self.window = tk.Tk()
        self.window.title("Whiteboard Sketchpad")
        self.window.protocol("WM_DELETE_WINDOW", self.on_close)  # Override close behavior
        self.canvas = tk.Canvas(self.window, width=600, height=600, bg='white')
        self.canvas.pack()

        # Bind mouse events
        self.canvas.bind('<Button-1>', self.start_draw)
        self.canvas.bind('<B1-Motion>', self.draw)
        self.canvas.bind('<ButtonRelease-1>', self.stop_draw)

        # Color menu
        color_menu = tk.Button(self.window, text="Choose Color", command=self.choose_color)
        color_menu.pack()

        # Eraser toggle button (text label; icon not needed here)
        eraser_btn = tk.Button(self.window, text="Toggle Eraser", command=self.toggle_eraser)
        eraser_btn.pack()

        # Submit and Close Buttons
        submit_btn = tk.Button(self.window, text="Submit", command=self.submit_sketch)
        submit_btn.pack()
        close_btn = tk.Button(self.window, text="Close", command=self.close_board)
        close_btn.pack()

        # Start the Tkinter main loop
        self.window.mainloop()

    def choose_color(self):
        # Open color chooser dialog
        color_code = colorchooser.askcolor(title="Choose a color")[1]
        if color_code:
            self.current_color = color_code
            self.is_erasing = False  # Ensure we're in drawing mode when color is selected
            self.canvas.config(cursor="pencil")  # Reset to drawing cursor

    def toggle_eraser(self):
        # Toggle between drawing and erasing mode
        self.is_erasing = not self.is_erasing
        self.current_color = 'white' if self.is_erasing else 'black'  # Erase using white "ink"
        if self.is_erasing:
            self.canvas.config(cursor=self.eraser_cursor)  # Set custom cursor for eraser mode
        else:
            self.canvas.config(cursor="pencil")  # Return to default drawing cursor

    def start_draw(self, event):
        self.last_x, self.last_y = event.x, event.y
        self.drawing = True

    def draw(self, event):
        if self.drawing:
            x, y = event.x, event.y
            line_width = self.eraser_size if self.is_erasing else 3  # Use larger size for eraser
            self.canvas.create_line(self.last_x, self.last_y, x, y, width=line_width, fill=self.current_color)
            self.last_x, self.last_y = x, y

    def stop_draw(self, event):
        self.drawing = False

    def submit_sketch(self):
        # Capture canvas content and process as an image
        self.save_canvas_to_image()
        # Clear the canvas after submission
        self.canvas.delete("all")

    def save_canvas_to_image(self):
        # Generate a unique file name for each sketch
        self.sketch_count += 1
        filename = f"Sketch{self.sketch_count}.png"

        # Capture the canvas content and save it as an image
        x = self.canvas.winfo_rootx()
        y = self.canvas.winfo_rooty()
        x1 = (x + self.canvas.winfo_width() )*1.3
        y1 = (y + self.canvas.winfo_height() )*1.2
        image = ImageGrab.grab(bbox=(x, y, x1, y1))
        image.save(filename)
        print(f"Sketch saved as {filename}")

    def on_close(self):
        # Save the current sketch before closing if there's any content
        self.save_canvas_to_image()
        self.close_board()

    def close_board(self):
        if self.window:
            self.window.destroy()

# Example usage
whiteboard_app = WhiteboardApp()
whiteboard_app.init_board()
