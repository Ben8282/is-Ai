print("welcome to the Ai image Detector")
print("note that this system is not 100 percent accurate.")

from pathlib import Path

from is_ai.ai_check import score
import gradio as gr

THRESHOLD = 0.5
HERE = Path(__file__).parent

# the js for the button for dark light
TOGGLE_THEME_JS = """
() => {
  const dark = document.body.classList.toggle("dark");
  const url = new URL(window.location.href);
  url.searchParams.set("__theme", dark ? "dark" : "light");
  history.replaceState(null, "", url);
}
"""

def check(image_path):
    if image_path is None:
        return "Upload a photo first"
    ai_chance = score(image_path)
    if ai_chance >= THRESHOLD:
        return f"Yes, AI (confidence {ai_chance:.0%})"
    else:
        return f"No, not AI (confidence {1 - ai_chance:.0%})"

with gr.Blocks(title="AI Image Detector") as demo:
    with gr.Row():
        gr.Markdown("# AI Image Detector")
        theme_button = gr.Button("🌓", size="sm", scale=0, min_width=48)
    image = gr.Image(type="filepath", label="Photo")
    button = gr.Button("Check")
    result = gr.Label(label="Result")
    button.click(check, inputs=image, outputs=result)
    theme_button.click(None, js=TOGGLE_THEME_JS)

def main():
    demo.launch(footer_links=[], favicon_path=HERE / "blank.png")

if __name__ == "__main__":
    main()




