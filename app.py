import streamlit as st
import time
import numpy as np
import pandas as pd
from PIL import Image

# -----------------------------------------------------------------------------
# Configuration
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="MonoGAN | AI Image Generator",
    page_icon="⬛",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Load CSS
with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Mock Data Generators
# -----------------------------------------------------------------------------
@st.cache_data
def generate_mock_images(noise_level, num_images):
    """Generate noisy monochromatic abstract gradients as mock GAN output"""
    images = []
    for i in range(num_images):
        # Create a mock grayscale image based on noise level
        base = np.random.rand(128, 128) * (noise_level / 100.0)
        # Add a smooth gradient overlay
        x, y = np.mgrid[-1:1:128j, -1:1:128j]
        gradient = np.exp(-(x**2 + y**2) / (np.random.uniform(0.1, 0.8)))
        
        output = (base * 0.3 + gradient * 0.7) * 255
        output = np.clip(output, 0, 255).astype(np.uint8)
        img = Image.fromarray(output, mode='L') # Grayscale mode
        images.append(img)
    return images

# -----------------------------------------------------------------------------
# Header
# -----------------------------------------------------------------------------
st.markdown("<h1>MonoGAN</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Generate AI Images with Adversarial Networks</p>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Layout
# -----------------------------------------------------------------------------
# We'll use a 1:2 layout. Controls/Training on the left, Output on the right.
col_left, col_right = st.columns([1, 2], gap="large")

# -----------------------------------------------------------------------------
# Left Column: Controls & Training Section
# -----------------------------------------------------------------------------
with col_left:
    st.markdown("### Model Controls")
    
    with st.container():
        # Generation settings
        noise_dim = st.slider("Latent Vector Noise (Z-dim)", min_value=10, max_value=200, value=100, step=10, help="Controls the amount of initial noise fed into the Generator.")
        num_samples = st.slider("Number of Samples", min_value=1, max_value=9, value=4, step=1)
        
        generate_clicked = st.button("Generate Samples", type="primary", use_container_width=True)

    st.markdown("---")
    st.markdown("### Training Status")
    
    # Initialize session state for training
    if 'training' not in st.session_state:
        st.session_state.training = False
    if 'epochs' not in st.session_state:
        st.session_state.epochs = 0
        st.session_state.gen_loss = 2.45
        st.session_state.disc_loss = 0.69
        
    start_train_col, stop_train_col, reset_train_col = st.columns(3)
    with start_train_col:
        # If clicked, pretend training starts
        if st.button("Start", use_container_width=True):
            st.session_state.training = True
    with stop_train_col:
        if st.button("Stop", use_container_width=True):
            st.session_state.training = False
    with reset_train_col:
        if st.button("Reset", use_container_width=True):
            st.session_state.training = False
            st.session_state.epochs = 0
            st.session_state.gen_loss = 2.45
            st.session_state.disc_loss = 0.69
    
    # Training Placeholder Display
    train_placeholder = st.empty()
    
    # Render static state first
    with train_placeholder.container():
        st.progress(st.session_state.epochs / 100.0 if st.session_state.epochs <= 100 else 1.0)
        st.markdown(f"<p style='text-align: right; font-size: 0.9rem;'>Epoch {st.session_state.epochs} / 100</p>", unsafe_allow_html=True)
        
        m_col1, m_col2 = st.columns(2)
        with m_col1:
            st.metric("Generator Loss", f"{st.session_state.gen_loss:.3f}", delta=None)
        with m_col2:
            st.metric("Discriminator Loss", f"{st.session_state.disc_loss:.3f}", delta=None)


# -----------------------------------------------------------------------------
# Right Column: Output Display
# -----------------------------------------------------------------------------
with col_right:
    st.markdown("### Output Generation")
    
    output_container = st.container()
    
    with output_container:
        if generate_clicked:
            with st.spinner("Generating artificial features..."):
                time.sleep(1.5) # Simulate processing delay
                images = generate_mock_images(noise_dim, num_samples)
                
                # Create a grid layout based on number of samples
                # Let's say max 3 cols
                cols = st.columns(3)
                for idx, img in enumerate(images):
                    col_idx = idx % 3
                    with cols[col_idx]:
                        # Make images expand to column width
                        st.image(img, use_container_width=True)
                        st.caption(f"Sample {idx+1}")
        else:
            # Empty state
            st.markdown("<div style='min-height: 400px; display: flex; align-items: center; justify-content: center; border: 1px dashed rgba(255,255,255,0.2); border-radius: 12px;'><p style='color: #666;'>Click 'Generate Samples' to view outputs.</p></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Live Training Loop (Mock)
# -----------------------------------------------------------------------------
if st.session_state.training and st.session_state.epochs < 100:
    for i in range(10): # simulate 10 epochs at a time so UI can update
        st.session_state.epochs += 1
        st.session_state.gen_loss = max(0.5, st.session_state.gen_loss - np.random.uniform(0.01, 0.05))
        st.session_state.disc_loss = min(1.0, st.session_state.disc_loss + np.random.uniform(0.005, 0.02))
        
        with train_placeholder.container():
            st.progress(st.session_state.epochs / 100.0)
            st.markdown(f"<p style='text-align: right; font-size: 0.9rem;'>Epoch {st.session_state.epochs} / 100</p>", unsafe_allow_html=True)
            
            m_col1, m_col2 = st.columns(2)
            with m_col1:
                gen_delta = f"{-np.random.uniform(0.01, 0.05):.3f}"
                st.metric("Generator Loss", f"{st.session_state.gen_loss:.3f}", delta=gen_delta, delta_color="inverse")
            with m_col2:
                disc_delta = f"{+np.random.uniform(0.005, 0.02):.3f}"
                st.metric("Discriminator Loss", f"{st.session_state.disc_loss:.3f}", delta=disc_delta, delta_color="normal")
        time.sleep(0.3)
    st.rerun() # Refresh to continue loop or respect 'Stop' btn correctly
