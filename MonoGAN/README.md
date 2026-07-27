# MonoGAN - A Generative Adversarial Network System

<div align="center">

![MonoGAN](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/status-active-success)
![License](https://img.shields.io/badge/license-MIT-blue)

**A visually striking, modern web application for interacting with Generative Adversarial Networks (GANs)**

[Features](#-features) • [Tech Stack](#-tech-stack) • [Installation](#-installation) • [Usage](#-usage) • [Project Structure](#-project-structure)

</div>

---

## 🎨 Overview

MonoGAN is an interactive dashboard built with Python and Streamlit that showcases GAN concepts through a futuristic, dark-mode interface. It allows users to generate monochromatic AI-driven mock images, adjust generation parameters, and monitor simulated training metrics in real-time.

### Visual Aesthetic

The UI strictly adheres to a premium, dark monochrome theme (black, charcoal, grey, white) complemented by:
- **Glassmorphism Panels:** Translucent, frosted glass cards with soft drop-shadows
- **Dynamic Interactions:** Hover zoom effects on generated images and smooth, glowing transitions on interactive buttons
- **Minimalist AI Vibe:** Clean lines, sleek typography (Inter), and an immersive, futuristic ambiance
- **Fully Custom Theming:** Vanilla CSS provides a standalone, premium web-app experience

---

## ✨ Key Features

- **🎲 Image Generation Dashboard**
  - Control the latent vector noise dimensions (Z-dim)
  - Adjust the number of generated samples (1-9)
  - View elegant grid display of mock-generated monochromatic images
  - Real-time preview of GAN output

- **📊 Live Training Monitor**
  - Track GAN training progression across epochs
  - Real-time progress bars and metric tracking
  - Monitor Discriminator and Generator loss values
  - Visual representation of training dynamics

- **⚙️ Interactive System Controls**
  - Start/Stop/Reset buttons for training simulation
  - Full control over generation parameters
  - Responsive UI with instant feedback

- **🎯 Premium User Experience**
  - Custom CSS styling with glassmorphism effects
  - Smooth animations and transitions
  - Professional dark-mode interface
  - Fully responsive design

---

## 🛠 Tech Stack

- **Backend:** Python 3.8+, Streamlit
- **Data & Visualization:** NumPy, Pillow (PIL)
- **Frontend Styling:** Vanilla CSS with Glassmorphism effects
- **Architecture:** Session state management for interactive components

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Bhagavathimurugesan816/MonoGAN---A-Generative-Adversarial-Network-system.git
   cd MonoGAN
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install manually:
   ```bash
   pip install streamlit numpy pillow
   ```

---

## 🚀 Usage

1. **Navigate to the project directory:**
   ```bash
   cd MonoGAN
   ```

2. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

3. **Open your browser:**
   - Local server address: `http://localhost:8501`
   - The application will load automatically

4. **Interact with the Dashboard:**
   - Adjust the "Latent Vector Noise" slider to control noise levels
   - Set the "Number of Samples" for generation
   - Click "Generate Samples" to create new images
   - Use Training Status buttons to simulate model training

---

## 📁 Project Structure

```
MonoGAN/
├── app.py              # Main Streamlit application
├── style.css           # Custom CSS styling (Glassmorphism)
├── README.md           # Project documentation
├── requirements.txt    # Python dependencies
└── images/            # Generated sample outputs (optional)
```

### File Descriptions

- **app.py:** Core application logic with Streamlit UI components, mock image generation, and session state management
- **style.css:** Custom CSS with glassmorphism effects, dark theme, hover animations, and responsive design
- **requirements.txt:** Project dependencies for easy setup

---

## 🎯 How It Works

### Mock Image Generation
The application generates monochromatic abstract gradient images using:
- Noise generation with controlled levels
- Smooth gradient overlays using exponential functions
- 128x128 pixel grayscale outputs
- Real-time rendering via PIL

### Training Simulation
- Mock training loop simulation with epoch tracking
- Configurable Generator and Discriminator loss metrics
- Interactive progress visualization
- Session state preservation for smooth UX

### UI Customization
- Streamlit page configuration for optimal layout
- CSS injection for premium dark-mode aesthetic
- Custom component styling with CSS variables
- Responsive grid system for image display

---

## 🤝 Contributing

Contributions are welcome! To contribute to MonoGAN:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

**Bhagavathimurugesan816**

- GitHub: [@Bhagavathimurugesan816](https://github.com/Bhagavathimurugesan816)
- Project: [MonoGAN Repository](https://github.com/Bhagavathimurugesan816/MonoGAN---A-Generative-Adversarial-Network-system)

---

## 📧 Support

If you encounter any issues or have questions, please open an issue on the GitHub repository.

---

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [NumPy](https://numpy.org/) and [Pillow](https://python-pillow.org/)
- Inspired by Generative Adversarial Networks research

---

<div align="center">

**Made with ❤️ by Bhagavathimurugesan816**

</div>
