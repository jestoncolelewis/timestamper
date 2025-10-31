# Timestamper

A desktop application that adds timestamp and location metadata overlays to images using EXIF data.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.7+-green)

## Features

- **EXIF DateTime Extraction**: Automatically extracts timestamp data from image metadata
- **Custom Location Overlays**: Add street address, city, state, and ZIP code to images
- **Visual Position Selector**: Choose from 4 corner positions for text placement using intuitive icons
- **Batch Processing**: Process multiple images at once
- **Error Handling**: Robust error reporting for images without metadata or processing issues
- **Cross-platform**: Works on Windows, macOS, and Linux

## Requirements

- Python 3.7 or higher
- Pillow (PIL) - For EXIF data extraction
- OpenCV - For image manipulation and text overlay
- Tkinter - For GUI (usually included with Python)

## Installation

### Option 1: Using pip with requirements.txt

1. Clone or download this repository:
   ```bash
   git clone <repository-url>
   cd timestamper
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Option 2: Manual installation

```bash
pip install Pillow>=10.0.0
pip install opencv-python>=4.8.0
```

## Usage

### Running the Application

```bash
python timestamper.py
```

### Step-by-Step Guide

1. **Enter Location Information** (optional):
   - Fill in Street, City, State, and ZIP fields
   - Leave fields empty if you only want the timestamp

2. **Select Text Position**:
   - Click one of the four corner icons to choose where text appears on images
   - Top-left, top-right, bottom-left, or bottom-right

3. **Select Images**:
   - Click the **OPEN** button
   - Choose one or more image files
   - Supported formats: JPG, JPEG, PNG, BMP, TIFF

4. **Process and Save**:
   - Click the **SAVE** button
   - Choose an output directory
   - Processed images will be saved with `ts_` prefix

### Example Output

For an image with EXIF datetime `2024:03:15 14:30:00` and address fields filled:

```
2024:03:15 14:30:00
123 Main Street
Springfield, IL 62701
```

This text will be overlaid in white at the selected corner position.

## Error Handling

The application handles various error scenarios:

- **No EXIF Data**: Images without datetime metadata will be listed in the error panel
- **Invalid File Types**: Non-image files are detected and reported
- **Permission Errors**: Notifies if output directory is not writable
- **Corrupted Images**: Reports files that cannot be read

Errors are displayed in the right panel and in completion dialogs.

## Configuration

You can modify text appearance by editing constants at the top of `timestamper.py`:

```python
FONT_SIZE = 3              # Size of text overlay
FONT_THICKNESS = 5         # Thickness of text stroke
FONT_COLOR = (255, 255, 255)  # RGB color (white)
LINE_SPACING = 105         # Vertical spacing between lines
MARGIN = 10                # Distance from edges
```

## Project Structure

```
timestamper/
├── timestamper.py       # Main application
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── upleft.png          # UI icon - top-left position
├── upright.png         # UI icon - top-right position
├── botleft.png         # UI icon - bottom-left position
└── botright.png        # UI icon - bottom-right position
```

## Troubleshooting

### "Missing Assets" Error

If you see an error about missing icon images, ensure all `.png` files are in the same directory as `timestamper.py`.

### "No date/time data" Errors

Some images don't have EXIF metadata, especially:
- Screenshots
- Images from social media (often stripped)
- Edited/processed images
- Some smartphone photos with location services disabled

### Permission Denied

- Ensure you have write permissions to the output directory
- Try selecting a different output location
- On macOS/Linux, avoid system directories

### Import Errors

If you get `ModuleNotFoundError`:
```bash
pip install --upgrade Pillow opencv-python
```

## Future Enhancements

Planned features for future releases:

- [x] Visual location selector with icons
- [x] Comprehensive error handling
- [ ] Preview functionality before saving
- [ ] GPS coordinates extraction from EXIF
- [ ] Configurable text styling (font, color, size) via GUI
- [ ] Support for video files
- [ ] Watermark/logo support
- [ ] Command-line interface
- [ ] Executable packages for easy distribution

## System Requirements

- **Operating System**: Windows 7+, macOS 10.12+, or Linux
- **Python**: 3.7 or higher
- **Memory**: 4GB RAM recommended for large images
- **Disk Space**: 50MB for application + space for output images

## License

Please contact the author for licensing information.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Contact

For questions, executables, or support, please contact the repository owner.

## Changelog

### Version 1.0.0 (2025)
- Complete rewrite with class-based architecture
- Added comprehensive error handling
- Added input validation
- Fixed error display bugs
- Added type hints and docstrings
- Converted to absolute paths for asset loading
- Improved user feedback with messageboxes
- Added file type filtering in open dialog

### Previous Versions
- Initial release with basic timestamp overlay functionality
- Added location selector with visual icons
- Added metadata checking
