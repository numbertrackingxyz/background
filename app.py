import gradio as gr
from rembg import remove
from PIL import Image

def process(img):
    if img is None: return None
    return remove(img)

demo = gr.Interface(fn=process, inputs=gr.Image(type="pil"), outputs=gr.Image(type="pil"))

if __name__ == "__main__":
    # Render ke liye port 10000 zaruri hai
    demo.launch(server_name="0.0.0.0", server_port=10000)
