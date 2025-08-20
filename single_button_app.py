import tkinter as tk
from tkinter import messagebox

class SingleButtonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Single Button App")
        self.root.geometry("400x300")
        self.root.configure(bg='#f0f0f0')
        
        # Center the window
        self.center_window()
        
        # Create main frame
        self.main_frame = tk.Frame(root, bg='#f0f0f0')
        self.main_frame.pack(expand=True, fill='both')
        
        # Create the single button
        self.button = tk.Button(
            self.main_frame,
            text="Click Me!",
            font=("Arial", 16, "bold"),
            bg='#4CAF50',
            fg='white',
            relief='raised',
            bd=3,
            padx=30,
            pady=15,
            cursor='hand2',
            command=self.button_click
        )
        self.button.pack(expand=True)
        
        # Add some styling
        self.button.bind('<Enter>', self.on_enter)
        self.button.bind('<Leave>', self.on_leave)
        
    def center_window(self):
        """Center the window on the screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def button_click(self):
        """Handle button click event"""
        messagebox.showinfo("Button Clicked!", "You clicked the button! 🎉")
    
    def on_enter(self, event):
        """Change button color when mouse enters"""
        self.button.configure(bg='#45a049')
    
    def on_leave(self, event):
        """Restore button color when mouse leaves"""
        self.button.configure(bg='#4CAF50')

def main():
    root = tk.Tk()
    app = SingleButtonApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()