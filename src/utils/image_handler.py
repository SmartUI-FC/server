import cv2
import numpy as np
import tempfile
import os


def extract_image(request, save_path='tempfiles/images'):
    if 'image' not in request.files:
        return None
    
    file = request.files['image']
    
    if file.filename == '':
        return None
    
    if file:
        # Read the image file into a NumPy array
        file_bytes = np.frombuffer(file.read(), np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        if image is not None:
            
            if not os.path.exists(save_path):
                os.makedirs(save_path)

            with tempfile.NamedTemporaryFile(delete=False, dir=save_path, suffix='.png') as temp_file:
                temp_file_name = temp_file.name
                # Save the image to the temporary file
                cv2.imwrite(temp_file_name, image)

            return temp_file_name
    
    return None