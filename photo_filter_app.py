import cv2
import numpy as np
from collections import deque
import time

class PhotoFilterApp:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        self.current_filter = None
        self.running = True
        
        self.blur_kernel = np.ones((5, 5), dtype=np.float32) / 25.0
        
        self.fps_history = deque(maxlen=30)
        self.frame_count = 0
        self.last_time = time.time()
        
    def apply_box_blur(self, frame):
        return cv2.filter2D(frame, -1, self.blur_kernel)
    
    def apply_canny_edge_detection(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 80, 150)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    def calculate_fps(self):
        current_time = time.time()
        elapsed = current_time - self.last_time
        
        if elapsed > 0:
            fps = 1.0 / elapsed
            self.fps_history.append(fps)
        
        self.last_time = current_time
        
        if self.fps_history:
            avg_fps = np.mean(self.fps_history)
            return avg_fps
        return 0
    
    def process_frame(self, frame):
        if self.current_filter == 'blur':
            return self.apply_box_blur(frame)
        elif self.current_filter == 'edge':
            return self.apply_canny_edge_detection(frame)
        else:
            return frame
    
    def run(self):
        print("Photo Filter Application")
        print("Controls:")
        print("  B - Apply Box Blur (5x5)")
        print("  C - Apply Canny Edge Detection")
        print("  N - No filter (normal)")
        print("  Q - Quit")
        print()
        
        while self.running:
            ret, frame = self.cap.read()
            
            if not ret:
                print("Failed to read frame")
                break
            
            processed_frame = self.process_frame(frame)
            
            avg_fps = self.calculate_fps()
            
            status_text = f"Filter: {self.current_filter if self.current_filter else 'None'} | FPS: {avg_fps:.1f}"
            cv2.putText(processed_frame, status_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            cv2.imshow('Photo Filter Application', processed_frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q') or key == ord('Q'):
                self.running = False
            elif key == ord('b') or key == ord('B'):
                self.current_filter = 'blur'
                print("Box Blur filter activated")
            elif key == ord('c') or key == ord('C'):
                self.current_filter = 'edge'
                print("Canny Edge Detection activated")
            elif key == ord('n') or key == ord('N'):
                self.current_filter = None
                print("No filter (normal view)")
        
        self.cleanup()
    
    def cleanup(self):
        self.cap.release()
        cv2.destroyAllWindows()
        print("Application closed")

if __name__ == "__main__":
    app = PhotoFilterApp()
    app.run()
