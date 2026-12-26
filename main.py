
from PIL import Image
import numpy as np
import os
import csv

BASE_PATH = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(BASE_PATH, "images")
OUTPUT_PATH = os.path.join(BASE_PATH, "output")

os.makedirs(OUTPUT_PATH, exist_ok=True)


def load_images():
    path1 = os.path.join(IMAGE_PATH, "images1.jpeg")
    path2 = os.path.join(IMAGE_PATH, "images2.jpeg")

    if not os.path.exists(path1) or not os.path.exists(path2):
        raise FileNotFoundError(
            "Both images must be inside the images folder."
        )

    image_a = Image.open(path1).convert("RGB")
    image_b = Image.open(path2).convert("RGB")

    image_a = image_a.resize((240, 240))
    image_b = image_b.resize((240, 240))

    matrix_a = np.asarray(image_a, dtype=np.uint8)
    matrix_b = np.asarray(image_b, dtype=np.uint8)

    return image_a, image_b, matrix_a, matrix_b


def perform_or_operation(matrix_a, matrix_b):
    result = np.bitwise_or(matrix_a, matrix_b)
    return result


def save_output(result):
    output_image = Image.fromarray(result, mode="RGB")

    output_path = os.path.join(
        OUTPUT_PATH, "OR_Result.png"
    )

    output_image.save(output_path)

    return output_path


def save_sample_calculation(matrix_a, matrix_b):
    row = 28
    col = 120

    pixel_a = matrix_a[row, col]
    pixel_b = matrix_b[row, col]

    pixel_result = np.bitwise_or(pixel_a, pixel_b)

    file_path = os.path.join(
        OUTPUT_PATH, "Sample_Pixel_OR.csv"
    )

    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Channel",
            "Image A Decimal",
            "Image A Binary",
            "Image B Decimal",
            "Image B Binary",
            "OR Result Binary",
            "OR Result Decimal"
        ])

        channels = ["Red", "Green", "Blue"]

        for i in range(3):
            a = int(pixel_a[i])
            b = int(pixel_b[i])
            result = int(pixel_result[i])

            writer.writerow([
                channels[i],
                a,
                format(a, "08b"),
                b,
                format(b, "08b"),
                format(result, "08b"),
                result
            ])

    return file_path


def run_project():

    image_a, image_b, matrix_a, matrix_b = load_images()

    print("Both Images Loaded Successfully!")

    result = perform_or_operation(matrix_a, matrix_b)

    print("Bitwise OR Operation Completed!")

    output_path = save_output(result)

    print("Output Image Saved:", output_path)

    sample_path = save_sample_calculation(
        matrix_a, matrix_b
    )

    print("Binary Calculation Saved:", sample_path)

    print("All Operations Completed Successfully!")


if __name__ == "__main__":
    run_project()
