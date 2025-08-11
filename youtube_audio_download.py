from yt_dlp import YoutubeDL

youtube_url = "https://www.youtube.com/watch?v=fGCJ2UxdmCg"
ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': 'audio.%(ext)s',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'wav',
        'preferredquality': '192',
    }],
}
with YoutubeDL(ydl_opts) as ydl:
    ydl.download([youtube_url])