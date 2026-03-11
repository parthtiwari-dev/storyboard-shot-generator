
from flask import Flask, render_template, request
from diffusers import StableDiffusionPipeline
import torch, os, uuid

app = Flask(__name__, template_folder="templates")

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"[Storyboard] Using device: {device}")

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16 if device.type == "cuda" else torch.float32,
    safety_checker=None,
    requires_safety_checker=False,
).to(device)

pipe.enable_attention_slicing()
os.makedirs("static", exist_ok=True)
print("[Storyboard] Pipeline ready ✓")

NEGATIVE_PROMPT = (
    "blurry, low quality, low resolution, deformed, ugly, bad anatomy, "
    "watermark, text, logo, cropped, worst quality, jpeg artifacts, "
    "oversaturated, amateur, grainy, flat lighting, cartoon, anime"
)

def build_cinematic_prompt(scene, shot_type, mood, movement):
    return (
        f"cinematic film still, {scene}, "
        f"{shot_type}, {mood} lighting, "
        f"shot on Arri Alexa, anamorphic lens, shallow depth of field, "
        f"movie scene, professional color grading, "
        f"8k resolution, photorealistic, highly detailed, "
        f"dramatic {mood} atmosphere, {movement} camera"
    )

def generate_image(prompt):
    filename = f"generated_image_{uuid.uuid4().hex[:8]}.png"
    save_path = os.path.join("static", filename)
    print(f"[Storyboard] Generating: {prompt[:80]}...")
    with torch.no_grad():
        result = pipe(
            prompt,
            negative_prompt=NEGATIVE_PROMPT,
            num_inference_steps=40,
            guidance_scale=8.5,
            height=512,
            width=768,
        )
    result.images[0].save(save_path)
    print(f"[Storyboard] Saved → {save_path}")
    return filename

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        scene    = request.form.get("scene_description", "").strip()
        shot     = request.form.get("shot_type", "Wide Shot")
        mood     = request.form.get("mood", "Natural daylight")
        movement = request.form.get("camera_movement", "Static")
        try:
            num_frames = max(1, min(int(request.form.get("num_frames", 3)), 4))
        except ValueError:
            num_frames = 3

        if not scene:
            return render_template("index.html", error="Please describe a scene.")

        default_shot_progression = ["Wide Shot", "Medium Shot", "Close-up", "Over-the-shoulder"]

        frames = []
        for i in range(1, num_frames + 1):
            frame_shot = default_shot_progression[i - 1] if shot == "Wide Shot" else shot
            prompt = build_cinematic_prompt(scene, frame_shot, mood, movement)
            img_filename = generate_image(prompt)
            frames.append({
                "index":             i,
                "image_path":        img_filename,
                "shot_type":         frame_shot,
                "mood":              mood,
                "movement":          movement,
                "short_description": scene if len(scene) <= 120 else scene[:117] + "...",
                "label":             f"Frame {i} — {frame_shot} · {mood}",
            })

        return render_template("show_storyboard.html", frames=frames, scene=scene, total=num_frames)

    return render_template("index.html", error=None)

@app.route("/health")
def health():
    return {"status": "ok", "device": str(device)}

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)