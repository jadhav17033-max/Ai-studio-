
# Convert to Shorts
ffmpeg -i input.mp4 -vf scale=1080:1920 output.mp4

# Add subtitles
ffmpeg -i input.mp4 -vf subtitles=sub.srt output.mp4
