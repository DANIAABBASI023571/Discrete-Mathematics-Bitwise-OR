
import streamlit as st
import numpy as np
from PIL import Image
from main import load_images, perform_or_operation

st.set_page_config(
    page_title="Bitwise OR Image Processor",
    page_icon="🖥️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #172033;
    color: white;
}
h1, h2, h3 {
    color: #D4AF37 !important;
}
p, label {
    color: white !important;
}
div.stButton > button {
    background-color: #D4AF37;
    color: #172033;
    border-radius: 8px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("DISCRETE MATHEMATICS")
st.subheader("Image Conversion into Binary & Bitwise OR")

st.markdown(
    "RGB Image Processing | Boolean Algebra | Python"
)

st.divider()

try:
    image_a, image_b, matrix_a, matrix_b = load_images()

    result = perform_or_operation(matrix_a, matrix_b)

    output_image = Image.fromarray(result)

    st.success("Bitwise OR Operation Completed Successfully!")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### ORIGINAL IMAGE A")
        st.image(image_a, use_container_width=True)

    with col2:
        st.markdown("### ORIGINAL IMAGE B")
        st.image(image_b, use_container_width=True)

    with col3:
        st.markdown("### PROCESSED OR RESULT")
        st.image(output_image, use_container_width=True)

    st.divider()

    st.subheader("Binary Pixel Calculation")

    row = 28
    col = 120

    pixel_a = matrix_a[row, col]
    pixel_b = matrix_b[row, col]
    pixel_result = result[row, col]

    channels = ["Red", "Green", "Blue"]

    for i, channel in enumerate(channels):

        a = int(pixel_a[i])
        b = int(pixel_b[i])
        r = int(pixel_result[i])

        with st.expander(channel + " Channel"):

            st.write("Image A:", format(a, "08b"), "=", a)
            st.write("Image B:", format(b, "08b"), "=", b)
            st.write("OR Result:", format(r, "08b"), "=", r)

    st.divider()

    st.subheader("Download Processed Image")

    from io import BytesIO

    buffer = BytesIO()
    output_image.save(buffer, format="PNG")

    st.download_button(
        label="Download OR Result",
        data=buffer.getvalue(),
        file_name="OR_Result.png",
        mime="image/png"
    )

except Exception as error:
    st.error("Project Error: " + str(error))

st.divider()

st.caption(
    "Discrete Mathematics Project | "
    "Developed by Dania Abbasi | SP26BSCS0057"
)
