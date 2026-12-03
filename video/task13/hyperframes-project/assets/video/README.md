src.mp4 is not committed (too large). Rebuild from the Drive source video:
  ffmpeg -i <source.mp4> -map 0:v:0 -an -c:v libx264 -crf 12 -pix_fmt yuv420p -r 60 assets/video/src.mp4
vo.m4a = original audio stream copied as-is (ffmpeg -map 0:a:0 -c:a copy).
