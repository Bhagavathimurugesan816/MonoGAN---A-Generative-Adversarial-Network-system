# MonoGAN

MonoGAN is a visually striking, modern web application designed for interacting with Generative Adversarial Networks (GANs). Built with Python and Streamlit, it serves as a conceptual, interactive dashboard that allows users to generate monochromatic, AI-driven mock images, adjust generation noise parameters, and monitor simulated live training metrics in a futuristic, dark-mode environment.

## Visual Aesthetic

The UI strictly adheres to a premium, dark monochrome theme (black, charcoal, grey, white) complemented by:
- **Glassmorphism Panels:** Translucent, frosted glass cards with soft drop-shadows.
- **Dynamic Interactions:** Hover zoom effects on generated images and smooth, glowing transitions on interactive buttons.
- **Minimalist AI Vibe:** Clean lines, sleek typography (Inter), and an immersive, futuristic ambiance.

## Key Features

- **Image Generation Dashboard:** Control the latent vector noise dimensions (Z-dim) and the number of returned samples, followed by an elegant grid display of the mock-generated images.
- **Live Training Monitor:** Track the mock progression of the GAN training process across epochs with active progress bars and metric deltas for both Discriminator and Generator loss.
- **System Controls:** Dedicated buttons allowing users to start, stop, or reset the model's mock training cycle interactively.
- **Custom Theming:** Deeply overridden CSS injected into Streamlit to hide default elements and provide a fully standalone, premium web-app experience.

## Tech Stack
- **Backend Layout & Logic:** Python 3, Streamlit
- **Aesthetic Customization:** Vanilla CSS (injected via Streamlit Markdown)
- **Data & Mock Generation:** NumPy, Pillow (PIL)

## Running the Application

1. Ensure you have Python 3 and the required dependencies installed:
   ```bash
   pip install streamlit numpy pillow
   ```
2. Navigate to the project directory and run the application:
   ```bash
   streamlit run app.py
   ```
3. Open your browser to the local server address (usually `http://localhost:8501`).
