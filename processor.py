import cv2
import numpy as np


def generate_grayscale(input_path, output_path):

    image = cv2.imread(input_path)

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    cv2.imwrite(output_path, gray)


def generate_edges(input_path, output_path):

    image = cv2.imread(input_path)

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    edges = cv2.Canny(
        gray,
        100,
        200
    )

    cv2.imwrite(output_path, edges)


def generate_silhouette(input_path, output_path):

    image = cv2.imread(input_path)

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    _, thresh = cv2.threshold(
        gray,
        127,
        255,
        cv2.THRESH_BINARY_INV
    )

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    silhouette = np.ones_like(gray) * 255

    cv2.drawContours(
        silhouette,
        contours,
        -1,
        (0, 0, 0),
        thickness=cv2.FILLED
    )

    cv2.imwrite(output_path, silhouette)