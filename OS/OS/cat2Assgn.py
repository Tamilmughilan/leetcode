import cv2
import numpy as np
import os
from scipy.stats import entropy
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

# Path to the images folder
base_dir = r'C:\sem5\ITA\test1\image.orig'

# Function to calculate entropy
def calculate_entropy(image_path):
    # Load the image in grayscale
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise FileNotFoundError(f"Image not found at {image_path}")
    # Calculate histogram
    hist = np.histogram(image, bins=256, range=(0, 255))[0]
    # Normalize histogram to get probabilities
    hist = hist / hist.sum()
    # Calculate entropy
    return entropy(hist, base=2)

# Step 1: Calculate entropy for each class based on ranges
class_entropies = {}
all_images = []

# Define the class ranges (for example: class 0 for images 0-99, class 1 for images 100-199, etc.)
num_classes = 10
images_per_class = 100
for class_index in range(num_classes):
    entropies = []
    for i in range(class_index * images_per_class, (class_index + 1) * images_per_class):
        img_path = os.path.join(base_dir, f"{i}.jpg")
        if os.path.isfile(img_path):
            entropy_value = calculate_entropy(img_path)
            entropies.append(entropy_value)
            all_images.append((img_path, str(class_index)))  # Use class index as label

    # Average entropy for each class
    if entropies:
        class_entropies[str(class_index)] = np.mean(entropies)

print("Class Entropies:", class_entropies)

# Step 2: Split data into training and testing sets
train_images, test_images = train_test_split(all_images, test_size=0.3, random_state=42)

# Step 3: Classify images based on entropy and calculate accuracy
def classify_image(image_path, class_entropies):
    # Calculate entropy of the test image
    test_entropy = calculate_entropy(image_path)
    # Find the class with the closest entropy
    closest_class = min(class_entropies, key=lambda k: abs(class_entropies[k] - test_entropy))
    return closest_class

# Predict classes for test images
true_labels = []
predicted_labels = []

for img_path, true_class in test_images:
    predicted_class = classify_image(img_path, class_entropies)
    true_labels.append(true_class)
    predicted_labels.append(predicted_class)

# Calculate testing accuracy
accuracy = accuracy_score(true_labels, predicted_labels)
print("Testing Accuracy:", accuracy)
