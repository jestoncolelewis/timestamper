"""
Timestamper Application

A desktop application that adds timestamp and location metadata to images.
Extracts EXIF datetime data from photos and overlays it along with
user-provided address information onto the images.
"""

from PIL import Image as Img, ExifTags, ImageTk, UnidentifiedImageError
import cv2 as cv
import os
from tkinter import (
    filedialog as fd,
    ttk,
    StringVar,
    IntVar,
    Tk,
    Listbox,
    messagebox
)
from typing import List, Tuple, Optional, Dict

# Configuration Constants
FONT = cv.FONT_HERSHEY_SIMPLEX
FONT_SIZE = 3
FONT_THICKNESS = 5
FONT_COLOR = (255, 255, 255)  # White
LINE_SPACING = 105
MARGIN = 10
TOP_OFFSET = 100
BOTTOM_OFFSET = 230
OUTPUT_PREFIX = "ts_"

# Text position configurations
POSITIONS = {
    1: "top_left",
    2: "top_right",
    3: "bottom_left",
    4: "bottom_right"
}


class TimestamperApp:
    """Main application class for the Timestamper GUI."""

    def __init__(self, root: Tk) -> None:
        """
        Initialize the Timestamper application.

        Args:
            root: The Tkinter root window
        """
        self.root = root
        self.root.title('Timestamper')
        self.images: List[str] = []

        # Get absolute path to script directory for image assets
        self.script_dir = os.path.dirname(os.path.abspath(__file__))

        # Configure window
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Create frames
        self.mainframe = ttk.Frame(self.root, padding='3 3 3 3')
        self.mainframe.grid(column=0, row=0, sticky='N S E W')

        self.locations_frame = ttk.Frame(self.root, padding='3 3 3 3')
        self.locations_frame.grid(column=2, row=0, sticky='N S E W')

        self.error_frame = ttk.Frame(self.root, padding='3 3 3 3')
        self.error_frame.grid(column=6, row=0, sticky='N S E W')

        self.button_frame = ttk.Frame(self.root, padding='3 3 3 3')
        self.button_frame.grid(column=2, row=7, sticky='N S E W')

        # Initialize variables
        self.street = StringVar()
        self.city = StringVar()
        self.state = StringVar()
        self.zip_code = StringVar()
        self.location_var = IntVar()

        # Create UI components
        self._create_text_entries()
        self._create_location_buttons()
        self._create_labels()
        self._create_buttons()
        self._create_error_listbox()

        # Set focus to first field
        self.street_entry.focus()

    def _create_text_entries(self) -> None:
        """Create text entry fields for address information."""
        self.street_entry = ttk.Entry(self.mainframe, textvariable=self.street)
        self.street_entry.grid(column=1, row=1)

        self.city_entry = ttk.Entry(self.mainframe, textvariable=self.city)
        self.city_entry.grid(column=1, row=2)

        self.state_entry = ttk.Entry(self.mainframe, textvariable=self.state)
        self.state_entry.grid(column=1, row=3)

        self.zip_entry = ttk.Entry(self.mainframe, textvariable=self.zip_code)
        self.zip_entry.grid(column=1, row=4)

    def _create_location_buttons(self) -> None:
        """Create radio buttons for text location selection."""
        try:
            # Use absolute paths for image assets
            upleft_path = os.path.join(self.script_dir, 'upleft.png')
            upright_path = os.path.join(self.script_dir, 'upright.png')
            botleft_path = os.path.join(self.script_dir, 'botleft.png')
            botright_path = os.path.join(self.script_dir, 'botright.png')

            self.upleft_img = ImageTk.PhotoImage(Img.open(upleft_path))
            self.upright_img = ImageTk.PhotoImage(Img.open(upright_path))
            self.botleft_img = ImageTk.PhotoImage(Img.open(botleft_path))
            self.botright_img = ImageTk.PhotoImage(Img.open(botright_path))

            top_left = ttk.Radiobutton(
                self.locations_frame,
                variable=self.location_var,
                value=1,
                image=self.upleft_img,
                padding='1'
            )
            top_left.grid(column=0, row=0, sticky='W')

            top_right = ttk.Radiobutton(
                self.locations_frame,
                variable=self.location_var,
                value=2,
                image=self.upright_img,
                padding='1'
            )
            top_right.grid(column=1, row=0, sticky='W')

            bottom_left = ttk.Radiobutton(
                self.locations_frame,
                variable=self.location_var,
                value=3,
                image=self.botleft_img,
                padding='1'
            )
            bottom_left.grid(column=0, row=1, sticky='W')

            bottom_right = ttk.Radiobutton(
                self.locations_frame,
                variable=self.location_var,
                value=4,
                image=self.botright_img,
                padding='1'
            )
            bottom_right.grid(column=1, row=1, sticky='W')

        except FileNotFoundError as e:
            messagebox.showerror(
                "Missing Assets",
                f"Could not find location icon images: {e}\n\n"
                "Please ensure upleft.png, upright.png, botleft.png, "
                "and botright.png are in the same directory as this script."
            )

    def _create_labels(self) -> None:
        """Create labels for text entry fields."""
        ttk.Label(self.mainframe, text='Street').grid(column=2, row=1, sticky='W')
        ttk.Label(self.mainframe, text='City').grid(column=2, row=2, sticky='W')
        ttk.Label(self.mainframe, text='State').grid(column=2, row=3, sticky='W')
        ttk.Label(self.mainframe, text='ZIP').grid(column=2, row=4, sticky='W')

    def _create_buttons(self) -> None:
        """Create action buttons."""
        ttk.Button(
            self.button_frame,
            text='OPEN',
            command=self.open_files
        ).grid(column=0, row=0)

        ttk.Button(
            self.button_frame,
            text='SAVE',
            command=self.save_images
        ).grid(column=1, row=0)

    def _create_error_listbox(self) -> None:
        """Create error display listbox (created once, updated as needed)."""
        self.errors: List[str] = []
        self.error_var = StringVar(value=self.errors)
        self.error_box = Listbox(
            self.error_frame,
            height=8,
            listvariable=self.error_var
        )
        self.error_box.grid(column=4, row=1, sticky='N')

    def open_files(self) -> None:
        """Open file dialog and select image files."""
        selected = fd.askopenfilenames(
            title="Select Images",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff"),
                ("All files", "*.*")
            ]
        )
        if selected:
            self.images = list(selected)
            messagebox.showinfo(
                "Files Selected",
                f"Selected {len(self.images)} image(s)"
            )

    def _validate_inputs(self) -> Tuple[bool, Optional[str]]:
        """
        Validate user inputs before processing.

        Returns:
            Tuple of (is_valid, error_message)
        """
        if not self.images:
            return False, "No images selected. Please click OPEN to select images."

        if self.location_var.get() == 0:
            return False, "Please select a text location (corner) for the timestamp."

        # Note: We allow empty address fields as they might be intentional

        return True, None

    def _extract_exif_datetime(self, image_path: str) -> Optional[str]:
        """
        Extract DateTime from EXIF data.

        Args:
            image_path: Path to the image file

        Returns:
            DateTime string if found, None otherwise
        """
        try:
            with Img.open(image_path) as exif_img:
                exif_data = {
                    ExifTags.TAGS[k]: v
                    for k, v in exif_img.getexif().items()
                    if k in ExifTags.TAGS
                }
                return exif_data.get('DateTime')
        except (UnidentifiedImageError, AttributeError, KeyError):
            return None

    def _calculate_text_position(
        self,
        text: str,
        img_width: int,
        img_height: int,
        line_index: int
    ) -> Tuple[int, int]:
        """
        Calculate text position based on selected location.

        Args:
            text: The text to be rendered
            img_width: Image width in pixels
            img_height: Image height in pixels
            line_index: Line number (0, 1, 2)

        Returns:
            Tuple of (x, y) coordinates
        """
        text_width = cv.getTextSize(text, FONT, FONT_SIZE, FONT_THICKNESS)[0][0]
        y_offset = line_index * LINE_SPACING

        location = self.location_var.get()

        if location == 1:  # top left
            return MARGIN, TOP_OFFSET + y_offset
        elif location == 2:  # top right
            return img_width - text_width - MARGIN, TOP_OFFSET + y_offset
        elif location == 3:  # bottom left
            return MARGIN, img_height - BOTTOM_OFFSET + y_offset
        elif location == 4:  # bottom right
            return img_width - text_width - MARGIN, img_height - BOTTOM_OFFSET + y_offset
        else:
            return MARGIN, TOP_OFFSET + y_offset

    def _process_single_image(
        self,
        image_path: str,
        output_dir: str
    ) -> Optional[str]:
        """
        Process a single image and add timestamp overlay.

        Args:
            image_path: Path to input image
            output_dir: Directory to save output image

        Returns:
            Error message if processing failed, None if successful
        """
        filename = os.path.basename(image_path)

        try:
            # Extract EXIF datetime
            datetime = self._extract_exif_datetime(image_path)
            if datetime is None:
                return f"No date/time data for {filename}"

            # Read image with OpenCV
            img = cv.imread(image_path)
            if img is None:
                return f"Could not read image: {filename}"

            # Prepare text lines
            city_state_zip = f"{self.city.get()}, {self.state.get()} {self.zip_code.get()}"
            text_lines = [datetime, self.street.get(), city_state_zip]

            # Get image dimensions
            height, width = img.shape[:2]

            # Add text to image
            for i, text in enumerate(text_lines):
                if text.strip():  # Only add non-empty lines
                    x, y = self._calculate_text_position(text, width, height, i)
                    cv.putText(img, text, (x, y), FONT, FONT_SIZE, FONT_COLOR, FONT_THICKNESS)

            # Save output image
            output_filename = f"{OUTPUT_PREFIX}{filename}"
            output_path = os.path.join(output_dir, output_filename)

            success = cv.imwrite(output_path, img)
            if not success:
                return f"Failed to save: {filename}"

            return None  # Success

        except PermissionError:
            return f"Permission denied: {filename}"
        except Exception as e:
            return f"Error processing {filename}: {str(e)}"

    def save_images(self) -> None:
        """Process and save all selected images with timestamp overlay."""
        # Validate inputs
        is_valid, error_msg = self._validate_inputs()
        if not is_valid:
            messagebox.showerror("Validation Error", error_msg)
            return

        # Select output directory
        output_dir = fd.askdirectory(title="Select Output Directory")
        if not output_dir:
            return  # User cancelled

        # Validate output directory
        if not os.path.isdir(output_dir):
            messagebox.showerror("Invalid Directory", "Selected output path is not a valid directory.")
            return

        if not os.access(output_dir, os.W_OK):
            messagebox.showerror("Permission Denied", "Cannot write to selected directory.")
            return

        # Clear previous errors
        self.errors.clear()

        # Process all images
        success_count = 0
        for image_path in self.images:
            error = self._process_single_image(image_path, output_dir)
            if error:
                self.errors.append(error)
            else:
                success_count += 1

        # Update error display
        self.error_var.set(self.errors)

        # Show completion message
        total = len(self.images)
        if self.errors:
            messagebox.showwarning(
                "Processing Complete with Errors",
                f"Successfully processed {success_count}/{total} images.\n"
                f"{len(self.errors)} error(s) occurred. Check the error list."
            )
        else:
            messagebox.showinfo(
                "Success",
                f"Successfully processed all {total} image(s)!\n"
                f"Output saved to: {output_dir}"
            )


def main() -> None:
    """Main entry point for the application."""
    root = Tk()
    app = TimestamperApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
