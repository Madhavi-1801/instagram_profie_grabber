import instaloader
import sys
import pprint


def get_profile(username):
    L = instaloader.Instaloader()

    # Disable unwanted downloads
    L.download_posts = False
    L.download_stories = False
    L.download_videos = False
    L.download_video_thumbnails = False
    L.save_metadata = False

    try:
        profile = instaloader.Profile.from_username(L.context, username)

        data = {
            "success": True,
            "profile": {
                "username": profile.username,
                "name": profile.full_name,
                "followers": profile.followers,
                "following": profile.followees,
                "posts": profile.mediacount,
                "bio": profile.biography,
                "profile_pic": str(profile.profile_pic_url)
            }
        }

        # Download profile picture
        L.download_profilepic(profile)

        return data

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


if __name__ == "__main__":
    if len(sys.argv) == 2:
        result = get_profile(sys.argv[1])
        pprint.pprint(result)
    else:
        print("Usage: python main.py <instagram_username>")
