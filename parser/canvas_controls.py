import tkinter as tk
from tkinter import ttk

class CanvasControls:
    def __init__(self, parent, width=900, height=600):
        self.parent = parent
        self.zoom_factor = 1
        self.pan_enabled =True
        self.frame =ttk.Frame(parent) # main frame

        #Toolbar
        self.toolbar=ttk.Frame(self.frame)
        self.toolbar.grid(row=0,column=0,columnspan=2 ,sticky ="ew",pady=5)

        #Zoom Buttons
        ttk.Button(self.toolbar,text ="Zoom Out" ,command =self.zoom_out).pack(side ="left",padx =3)
        ttk.Button(self.toolbar,text ="Zoom In" ,command =self.zoom_in).pack(side ="left",padx =3)

        #Pan Button
        self.pan_button = ttk.Button(self.toolbar,text ="Pan" ,command =self.toggle_pan)
        self.pan_button.pack(side ="left",padx =3)

        #Reset Button
        ttk.Button(self.toolbar,text ="Reset View" ,command =self.reset_view).pack(side ="left",padx =3)

        self.canvas=tk.Canvas(
            self.frame,
            width = width,
            height = height,
            background="white",
            scrollregion=(0,0,width,height),
            takefocus=True
        )
        self.canvas.grid(row=1, column=0, sticky="nsew")

        # Vertical scrollbar
        self.v_scrollbar = ttk.Scrollbar(
            self.frame,
            orient="vertical",
            command=self.canvas.yview
        )

        self.v_scrollbar.grid(row=1, column=1, sticky="ns")

        # Horizontal scrollbar
        self.h_scrollbar = ttk.Scrollbar(
            self.frame,
            orient="horizontal",
            command=self.canvas.xview
        )

        self.h_scrollbar.grid(row=2, column=0, sticky="ew")

        self.canvas.config(
            xscrollcommand=self.h_scrollbar.set,
            yscrollcommand=self.v_scrollbar.set
        )
        #Expand
        self.frame.rowconfigure(1,weight =1)
        self.frame.columnconfigure(0,weight=1)
        
        #Mouse Event
        self.canvas.bind("<ButtonPress-1>", self.start_pan)
        self.canvas.bind("<B1-Motion>", self.drag_pan)

        self.canvas.bind("<MouseWheel>", self.mouse_zoom) # mouse wheel for windows
        #for linux
        self.canvas.bind("<Button-4>", self.mouse_zoom) #scroll Up
        self.canvas.bind("<Button-5>", self.mouse_zoom) #scroll down

        #Keyboard Shortcut
        self.canvas.bind("<KeyPress>", self.handle_keyboard)
        self.canvas.bind("<Button-1>", self.start_pan)
        self.canvas.after_idle(self.canvas.focus_set)

        #Arrows
        self.canvas.bind("<Left>", lambda e: self.canvas.xview_scroll(3, "units"))
        self.canvas.bind("<Right>", lambda e: self.canvas.xview_scroll(-3, "units"))
        self.canvas.bind("<Up>", lambda e: self.canvas.yview_scroll(3, "units"))
        self.canvas.bind("<Down>", lambda e: self.canvas.yview_scroll(-3, "units"))

        self.canvas.focus_set()

    def pack(self, **kwargs):
        self.frame.pack(**kwargs)

    def grid(self, **kwargs):
        self.frame.grid(**kwargs)

    def update_scroll_region(self):
        bbox = self.canvas.bbox("all")

        if bbox:
            padding = 50

            self.canvas.configure(
                scrollregion=(
                    bbox[0] - padding,
                    bbox[1] - padding,
                    bbox[2] + padding,
                    bbox[3] + padding
                )
            )

    def zoom(self,factor,mouse_x=None, mouse_y=None):
        new_zoom = self.zoom_factor * factor

        if new_zoom < 0.2 or new_zoom >5:
            return

        if mouse_x is None or mouse_y is None:
            mouse_x = self.canvas.winfo_width() / 2
            mouse_y = self.canvas.winfo_height() / 2

        # Convert mouse position to canvas coordinates
        canvas_x = self.canvas.canvasx(mouse_x)
        canvas_y = self.canvas.canvasy(mouse_y)

        self.canvas.scale("all",canvas_x,canvas_y,factor,factor)
        self.zoom_factor = new_zoom
        self.update_scroll_region()

        # Keep the mouse position fixed on screen
        bbox = self.canvas.bbox("all")
        if bbox:
            # Position the same point beneath the mouse
            target_x = canvas_x * factor
            target_y = canvas_y * factor

            region_width = bbox[2] - bbox[0]
            region_height = bbox[3] - bbox[1]

        if region_width > 0:
            self.canvas.xview_moveto(
                max(0, min(1,
                    (target_x - mouse_x - bbox[0]) / region_width
                ))
            )

        if region_height > 0:
            self.canvas.yview_moveto(
                max(0, min(1,
                    (target_y - mouse_y - bbox[1]) / region_height
                ))
            )


    def mouse_zoom(self,event):
        if event.num ==4:
            factor =1.2

        elif event.num ==5:
            factor =1/1.2

        elif event.delta >0:
            factor =1.2

        else:
            factor =1/1.2

        self.zoom(factor,event.x, event.y)
        return "break"
    def zoom_in(self,event =None):
        self.zoom(1.2)
        return "break"

    def zoom_out(self,event =None):
        self.zoom(1/1.2)
        return "break"

    def toggle_pan(self):

        self.pan_enabled = not self.pan_enabled

        if self.pan_enabled:
            self.pan_button.configure(text="Pan: ON")
            self.canvas.configure(cursor="fleur")

        else:
            self.pan_button.configure(text="Pan: OFF")
            self.canvas.configure(cursor="arrow")

    # Start dragging
    def start_pan(self, event):
        self.canvas.focus_set() 
        if self.pan_enabled:
            self.canvas.scan_mark(event.x, event.y)

    # Move canvas
    def drag_pan(self, event):

        if self.pan_enabled:
            self.canvas.scan_dragto(event.x, event.y, gain=1)

    # Reset zoom and position
    def reset_view(self, event=None):

        if self.zoom_factor != 1.0:

            inverse_factor = 1 / self.zoom_factor

            self.canvas.scale(
                "all", 0, 0,
                inverse_factor,
                inverse_factor
            )

            self.zoom_factor = 1.0

        self.update_scroll_region()

        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)

        return "break"
     

    def handle_keyboard(self, event):

        ctrl_pressed = (event.state & 0x4) != 0
        key = event.keysym

        if ctrl_pressed and key in ("plus", "equal", "KP_Add"):
            self.zoom_in()
            return "break"

        elif ctrl_pressed and key in ("minus", "KP_Subtract"):
            self.zoom_out()
            return "break"

        elif ctrl_pressed and key in ("0", "KP_0"):
            self.reset_view()
            return "break"

        # Arrow keys
        elif key == "Left":
            self.canvas.xview_scroll(3, "units")

        elif key == "Right":
            self.canvas.xview_scroll(-3, "units")

        elif key == "Up":
            self.canvas.yview_scroll(3, "units")

        elif key == "Down":
            self.canvas.yview_scroll(-3, "units")

        return "break"