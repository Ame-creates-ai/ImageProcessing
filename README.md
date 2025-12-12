# Real-Time Photo Filter Application

A Python-based real-time photo filter application that captures webcam video and applies various image processing filters with keyboard controls.

## Features

### Video Capture
- Real-time webcam capture at 640x480 resolution
- 30 FPS target frame rate
- Support for loading images (can be extended)

### Filters Implemented

#### 1. Box Blur Filter
- **Kernel Size**: 5×5
- **Kernel Values**: All equal to 1/25 (normalized)
- **Activation**: Press 'B'
- **Implementation**: Uses `cv2.filter2D()` for efficient convolution

#### 2. Canny Edge Detection
- **Lower Threshold**: 80
- **Upper Threshold**: 150
- **Activation**: Press 'C'
- **Output**: Edge map displayed in color (converted from grayscale)

### Keyboard Controls
- **B** - Apply Box Blur filter
- **C** - Apply Canny Edge Detection
- **N** - Remove filter (normal view)
- **Q** - Quit application

### Performance Monitoring
- Real-time FPS counter displayed on screen
- Average FPS calculated over 30-frame window
- Performance metrics shown in window title

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure you have a working webcam connected to your system.

## Usage

### Basic Version
```bash
python photo_filter_app.py
```

### Optimized Version (Recommended for better performance)
```bash
python photo_filter_app_optimized.py
```

## Performance Optimization Techniques

The optimized version includes several techniques to achieve 30 FPS:

### 1. **Multi-threaded Architecture**
- Separate thread for frame capture
- Main thread handles processing and display
- Prevents blocking between capture and rendering

### 2. **Minimal Buffer Size**
- `BUFFERSIZE` set to 1 frame
- Reduces latency and memory usage
- Prevents frame queue buildup

### 3. **Frame Skipping**
- If processing falls behind, older frames are automatically skipped
- Uses `deque(maxlen=1)` to maintain only the latest frame

### 4. **Efficient Operations**
- Uses OpenCV's optimized `cv2.filter2D()` for convolution
- Canny edge detection uses OpenCV's C++ implementation
- Minimal Python loops in hot path

### 5. **Resolution Optimization**
- 640x480 resolution balances quality and performance
- Can be adjusted based on system capabilities

### 6. **FPS Monitoring**
- Real-time FPS calculation helps identify bottlenecks
- 30-frame rolling average provides stable metric

## Performance Benchmarks

Expected performance on typical hardware:
- **No Filter**: 30+ FPS
- **Box Blur (5×5)**: 25-30 FPS
- **Canny Edge Detection**: 20-28 FPS

*Actual FPS depends on system CPU/GPU capabilities and background processes*

## Troubleshooting

### Low FPS
1. **Reduce resolution**: Modify `FRAME_WIDTH` and `FRAME_HEIGHT` in the code
2. **Close background applications**: Free up CPU resources
3. **Check camera settings**: Some cameras have high latency
4. **Use optimized version**: `photo_filter_app_optimized.py` includes threading

### Webcam Not Found
- Ensure webcam is connected and not in use by other applications
- Try changing camera index from 0 to 1 or 2 if multiple cameras exist
- Check system permissions for camera access

### Blurry or Distorted Output
- Adjust camera focus (usually auto-focus works well)
- Check lighting conditions
- Verify camera resolution settings

## Technical Details

### Box Blur Implementation
```
Kernel (5×5):
[1/25  1/25  1/25  1/25  1/25]
[1/25  1/25  1/25  1/25  1/25]
[1/25  1/25  1/25  1/25  1/25]
[1/25  1/25  1/25  1/25  1/25]
[1/25  1/25  1/25  1/25  1/25]
```

Applied using `cv2.filter2D()` which uses efficient convolution algorithms.

### Canny Edge Detection
- Converts frame to grayscale
- Applies Gaussian blur internally
- Computes image gradients
- Applies non-maximum suppression
- Uses hysteresis thresholding with thresholds 80 and 150
- Output converted back to BGR for display

## Dependencies

- **OpenCV (cv2)**: Image processing and video capture
- **NumPy**: Numerical operations and kernel creation

## Future Enhancements

- Sharpen filter implementation
- Morphological operations (dilate, erode)
- Color space conversions (HSV, LAB)
- Real-time histogram equalization
- Image file loading and processing
- Filter parameter adjustment via keyboard
- Video recording capability
- GPU acceleration using CUDA

## License

This project is provided as-is for educational purposes.
