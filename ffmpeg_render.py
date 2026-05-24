
import os

def render_video():
    cmd = "ffmpeg -i input.mp4 output.mp4"
    os.system(cmd)
