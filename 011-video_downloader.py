import yt_dlp
import os



def download_video(url, output_folder="Downloads", quality="best",audio_only =False):

    os.makedirs(output_folder, exist_ok=True)

    # yt-dlp options
    ydl_opts = {
        # Save with video title
        "outtmpl": f"{output_folder}/%(title)s.%(ext)s",
        "progress_hooks":[
            lambda d:(
                print(f"Downloading:{d['_percent_str']}")
                if d["status"] == "downloading"
                else None
            )
        ],
        "quiet":False,
    }

    if audio_only:
        ydl_opts["format"]= "bestaudio/best"
        ydl_opts["postprocessors"]=[
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192"
            }
            ]
    elif quality == "best":
        ydl_opts["format"] ="bestvideo+bestaudio/best"
    else:
        ydl_opts["format"] = quality

    try:
        print(f"Starting download from: {url}")
        with yt_dlp.YoutubeDL(ydl_opts)as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            print(f"\n Download Completed!")
            print(f" Saved as:{filename}")
            return filename
    except Exception as e:
        print(f" Download Failed: {e}")
        return None
    

if __name__ == "__main__":
# Enter your video link here
    video_url = "https://vimeo.com/91303466?fl=pl&fe=sh"

    download_video(
        url= video_url,
        output_folder="MyVideos",
        quality="best",
        audio_only=False,
    )