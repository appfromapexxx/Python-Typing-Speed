import random
import time
import customtkinter as ctk  # type: ignore

# 設定外觀模式和顏色主題
ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("dark-blue")  # Themes: "blue" (standard), "green", "dark-blue"

TITLE = "英打測速專家"
PROMPT = "Typing Speed Test"
TARGET_TEXTS = [
    "The quick brown fox jumps over the lazy dog",
    "Pack my box with five dozen liquor jugs",
    "How vexingly quick daft zebras jump",
    "Sphinx of black quartz judge my vow",
    "Two driven jocks help fax my big quiz",
    "Practice makes perfect for every skill",
    "Consistency is key to mastering typing",
    "Accuracy is more important than raw speed",
]
WORD_SIZE = 5


class TypingSpeedApp(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()

        self.title(TITLE)
        self.geometry("900x600")

        # Grid layout configuration
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 1, 2, 3, 4), weight=1)

        self.target_text = random.choice(TARGET_TEXTS)
        self.start_time: float | None = None
        self.is_running = False

        self._init_ui_vars()
        self._build_ui()
        self.center_window()
        
        # Initialize text display
        self._update_target_text_display()

    def _init_ui_vars(self) -> None:
        self.result_var = ctk.StringVar(value="")
        self.status_var = ctk.StringVar(value="準備好後，按「開始」或直接輸入")
        
    def _build_ui(self) -> None:
        # Title
        self.title_label = ctk.CTkLabel(
            self, 
            text=PROMPT, 
            font=("Roboto Medium", 40),
            text_color=("gray10", "gray90")
        )
        self.title_label.grid(row=0, column=0, padx=20, pady=(40, 20))

        # Target Text Display (Using Textbox for rich text/tags)
        self.target_textbox = ctk.CTkTextbox(
            self, 
            font=("Courier New", 24),
            width=800,
            height=100,
            fg_color=("white", "gray20"),
            corner_radius=8,
            wrap="word",
            state="disabled" # Read-only initially
        )
        self.target_textbox.grid(row=1, column=0, padx=40, pady=20)
        
        # Configure tags for highlighting
        self.target_textbox.tag_config("correct", foreground="#2ECC71") # Green
        self.target_textbox.tag_config("incorrect", foreground="#E74C3C") # Red
        self.target_textbox.tag_config("default", foreground="gray90")

        # Input Area
        self.entry_var = ctk.StringVar()
        self.entry_var.trace_add("write", self._on_entry_change)
        
        self.entry = ctk.CTkEntry(
            self, 
            textvariable=self.entry_var,
            width=600, 
            height=50,
            font=("Helvetica", 24),
            placeholder_text="在此輸入..."
        )
        self.entry.grid(row=2, column=0, padx=20, pady=20)
        self.entry.bind("<Key>", self._on_key_press)
        self.entry.bind("<Return>", self.finish)

        # Buttons Frame
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.grid(row=3, column=0, pady=20)

        self.reset_btn = ctk.CTkButton(
            self.btn_frame, 
            text="重置", 
            command=self.reset,
            font=("Roboto Medium", 16),
            fg_color="transparent",
            border_width=2,
            text_color=("gray10", "gray90")
        )
        self.reset_btn.grid(row=0, column=0, padx=10)

        self.start_btn = ctk.CTkButton(
            self.btn_frame, 
            text="開始", 
            command=self.play,
            font=("Roboto Medium", 16)
        )
        self.start_btn.grid(row=0, column=1, padx=10)

        self.finish_btn = ctk.CTkButton(
            self.btn_frame, 
            text="結束", 
            command=self.finish,
            font=("Roboto Medium", 16),
            fg_color="#C0392B",
            hover_color="#E74C3C"
        )
        self.finish_btn.grid(row=0, column=2, padx=10)

        # Status & Result
        self.status_label = ctk.CTkLabel(
            self, 
            textvariable=self.status_var, 
            font=("Roboto", 16),
            text_color="gray"
        )
        self.status_label.grid(row=4, column=0, pady=(10, 0))

        self.result_label = ctk.CTkLabel(
            self, 
            textvariable=self.result_var, 
            font=("Roboto Medium", 36),
            text_color=("#2ECC71", "#2ECC71")
        )
        self.result_label.grid(row=5, column=0, pady=(0, 40))

    def center_window(self) -> None:
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')

    def _update_target_text_display(self) -> None:
        self.target_textbox.configure(state="normal")
        self.target_textbox.delete("1.0", "end")
        self.target_textbox.insert("1.0", self.target_text)
        self.target_textbox.configure(state="disabled")

    def _on_entry_change(self, *args: object) -> None:
        """Handle real-time syntax highlighting"""
        if not self.is_running and self.entry.get() and self.start_time is None:
             # Auto-start if typing happens without clicking start
             self.play()

        current_input = self.entry.get()
        self.target_textbox.configure(state="normal")
        
        # Clear all tags first
        self.target_textbox.tag_remove("correct", "1.0", "end")
        self.target_textbox.tag_remove("incorrect", "1.0", "end")

        for i, char in enumerate(current_input):
            if i >= len(self.target_text):
                break
                
            index = f"1.{i}"
            next_index = f"1.{i+1}"
            
            if char == self.target_text[i]:
                self.target_textbox.tag_add("correct", index, next_index)
            else:
                self.target_textbox.tag_add("incorrect", index, next_index)
                
        self.target_textbox.configure(state="disabled")

        # Auto-finish if length matches
        if len(current_input) >= len(self.target_text):
            self.finish()

    def reset(self) -> None:
        self.start_time = None
        self.is_running = False
        self.target_text = random.choice(TARGET_TEXTS)
        
        self.result_var.set("")
        self.status_var.set("準備好後，按「開始」或直接輸入")
        
        # Reset Entry
        self.entry.delete(0, "end")
        self.entry.configure(border_color=("gray70", "gray30"))
        
        # Reset Textbox
        self._update_target_text_display()
        self.entry.focus_set()

    def _on_key_press(self, event: object) -> None:
        if not self.is_running:
             # Don't start if it's just a modifier key
             if event.char and len(event.char) == 1:
                self.play()

    def play(self) -> None:
        if not self.is_running:
            self.start_time = time.perf_counter()
            self.is_running = True
            self.status_var.set("計時中... 加油！")
        self.entry.focus_set()

    def finish(self, _event: object | None = None) -> None:
        if not self.is_running or self.start_time is None:
            if self.entry.get():
                 pass 
            else:
                self.status_var.set("請先開始輸入")
                self.result_var.set("")
                return

        input_text = self.entry.get()
        
        if input_text == self.target_text:
            elapsed_minutes = max((time.perf_counter() - self.start_time) / 60, 1e-6)
            words = len(self.target_text) / WORD_SIZE
            wpm = round(words / elapsed_minutes)
            self.result_var.set(f"{wpm} WPM (字/分)")
            self.status_var.set("完成！完美！")
            self.entry.configure(border_color="#2ECC71") # Green
            self.is_running = False
        else:
            self.status_var.set("輸入內容不符，請檢查錯誤")
            self.result_var.set("")
            self.entry.configure(border_color="#E74C3C") # Red

if __name__ == "__main__":
    app = TypingSpeedApp()
    app.mainloop()

