# Imageify 🎬

Welcome to Imageify! Evolved from a simple text-to-image tool into a **cinematic storyboard generator** powered by Flask and Stable Diffusion. Describe a scene, pick your shot style, and get a full storyboard frame sequence with a shot list.

## Features ✨

🎬 Generate 1–4 cinematic storyboard frames from a single scene description  
🎥 Choose shot type, mood/lighting, and camera movement per storyboard  
📋 Auto-generates a structured shot list alongside each frame  
🔄 Smart shot progression — Wide → Medium → Close-up across frames  
💻 Easy-to-use web interface powered by Flask  
⚡ GPU-accelerated via Stable Diffusion (CPU supported, slower)  

## Getting Started 🚀

1. Clone this repository to your local machine.
2. Install the required dependencies using `pip install -r requirements.txt`.
3. Run the Flask app using `python app.py`.
4. Access Imageify in your web browser at `http://localhost:5000`.

> ⚠️ GPU strongly recommended. CPU inference is ~4 min/frame. On GPU ~15 sec/frame.

## Usage 🎉

1. Describe your scene in the text area.
2. Pick shot type, mood/lighting, camera movement, and number of frames.
3. Hit **Generate Storyboard** and get your cinematic frames + shot list!

## Inspiration 💡

Inspired by tools like [LTX Studio's storyboard generator](https://ltx.studio/platform/ai-storyboard-generator) and [film pitch deck practices](https://firstdraftfilmworks.com/blog/the-complete-guide-to-creating-a-film-pitch-deck/). The focus here is on cinematic framing and shot labeling — not just raw image generation.

## Contributing 🤝

Contributions are welcome! Feel free to open an issue or submit a pull request.

---

Happy storyboarding! 🎬
