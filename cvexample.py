import cv2
import numpy as np
import torch

# Open the AVI file
cap = cv2.VideoCapture("build/three_cups.avi")

while True:
    ret, frame = cap.read()

    # Break the loop if the video ends
    if not ret:
        break

