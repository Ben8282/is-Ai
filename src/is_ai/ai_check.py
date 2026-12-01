from huggingface_hub import snapshot_download
import sys

path = snapshot_download("abacusai/Smaug-AI-Image-Detector")
sys.path.insert(0, path)
from smaug_image_detect import SmaugImageDetect

detector = SmaugImageDetect.from_pretrained(path)        # NVIDIA GPU, Apple Silicon (Metal) or CPU, picked automatically
def score(image_path):
    return detector(image_path)
