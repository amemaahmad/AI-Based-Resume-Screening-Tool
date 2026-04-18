import streamlit as st
import os

def show_template_gallery():
    st.subheader("🖼️ Resume Templates Gallery")

    template_folder = "templates"  # where your .docx templates are stored
    image_folder = "pages"         # where your image previews are stored

    # Get all .docx templates
    templates = [f for f in os.listdir(template_folder) if f.endswith(".docx")]

    for template_file in templates:
        # Remove file extension to get template name (e.g., Creative)
        template_name = os.path.splitext(template_file)[0]

        # Check for JPG or PNG preview
        jpg_path = os.path.join(image_folder, f"{template_name}.jpg")
        png_path = os.path.join(image_folder, f"{template_name}.png")

        preview_path = jpg_path if os.path.exists(jpg_path) else (
            png_path if os.path.exists(png_path) else None
        )

        col1, col2 = st.columns([1, 4])
        with col1:
            if preview_path:
                st.image(preview_path, width=100)
            else:
                st.warning(f"Preview not found for {template_file}")

        with col2:
            st.markdown(f"**{template_name}**")
            if st.button(f"Download {template_name}", key=template_name):
                with open(os.path.join(template_folder, template_file), "rb") as f:
                    st.download_button(
                        label="📥 Click to Download",
                        data=f,
                        file_name=template_file,
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    )
