import cv2
import numpy as np

def extract_image(request):
    if 'image' not in request.files:
        return None
    
    file = request.files['image']
    
    if file.filename == '':
        return None
    
    if file:
        # Read the image file into a NumPy array
        file_bytes = np.frombuffer(file.read(), np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        return image
    
    return None