import numpy as np
import matplotlib.pyplot as plt
import os  

def downsample_upsample(image_path):
    
    # Read image
    image = plt.imread(image_path)
    
    # grayscale images
    if len(image.shape) == 2:
        image = image[:, :, np.newaxis]
    
    downsample_sizes = [512, 256, 128, 64, 32]
    processed_images = []

    for target_size in downsample_sizes:
        # Downsample
        downsampled = np.zeros((target_size, target_size, image.shape[2]), dtype=image.dtype)
        
        for i in range(target_size):
            for j in range(target_size):
                # Map source pixel coordinates
                src_x = int(i * (image.shape[0] / target_size))
                src_y = int(j * (image.shape[1] / target_size))
                downsampled[i, j] = image[src_x, src_y]
        
        # Upsample back to 1024x1024
        upsampled = np.zeros((1024, 1024, image.shape[2]), dtype=image.dtype)
        
        for i in range(1024):
            for j in range(1024):
                # Map back to downsampled image
                src_x = int(i * (target_size / 1024))
                src_y = int(j * (target_size / 1024))
                upsampled[i, j] = downsampled[src_x, src_y]
        
        processed_images.append(upsampled)
        
        # Display the result
        plt.figure()
        plt.title(f'Downsampled {target_size}x{target_size} -> Upsampled to 1024x1024')
        plt.imshow(upsampled.squeeze(), cmap='viridis' if image.shape[2] == 1 else None)
        plt.axis('off')
        plt.show()
    
    return processed_images

def gray_level_reduction(image_path):
    """Reduce gray levels """
    # Read image
    image = plt.imread(image_path)
    
    # Convert to grayscale if color image
    if len(image.shape) == 3 and image.shape[2] > 1:
        grayscale_image = np.mean(image, axis=2)
    else:
        grayscale_image = image.copy()
    
    gray_levels = [128, 64, 32, 16, 8, 4, 2]
    processed_images = []
    
    for level in gray_levels:
        # Create output image
        reduced_image = np.zeros_like(grayscale_image)
        
        # Quantization step
        step = 256 // level
        
        for i in range(grayscale_image.shape[0]):
            for j in range(grayscale_image.shape[1]):
                # Reduce gray levels
                pixel_value = grayscale_image[i, j]
                reduced_pixel = int(pixel_value // step) * step
                reduced_image[i, j] = reduced_pixel
        
        processed_images.append(reduced_image)
        
        # Display the result
        plt.figure()
        plt.title(f'Gray Level Reduction to {level} Levels')
        plt.imshow(reduced_image, cmap='gray')
        plt.axis('off')
        plt.show()
    
    return processed_images


image_path = '/Users/sharingan/Desktop/MV/rose.jpg'   

# Check if image exists
if os.path.exists(image_path):
    # Perform downsampling and upsampling
    downsample_upsample(image_path)

    # Perform gray level reduction
    gray_level_reduction(image_path)
    print("Image processing completed successfully.")
else:
    print(f"Image not found at {image_path}")