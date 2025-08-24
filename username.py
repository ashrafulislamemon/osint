import requests
import json


PLATFORMS = {
    "Instagram": "https://www.instagram.com/{}",
    "Twitter": "https://twitter.com/{}",
    "Facebook": "https://www.facebook.com/{}",
    "TikTok": "https://www.tiktok.com/@{}",
    "GitHub": "https://github.com/{}",
    "Reddit": "https://www.reddit.com/user/{}",
    "YouTube": "https://www.youtube.com/@{}",
    "Pinterest": "https://www.pinterest.com/{}",
    "Snapchat": "https://www.snapchat.com/add/{}",
    "Tumblr": "https://{}.tumblr.com",
    "Medium": "https://medium.com/@{}",
    "Spotify": "https://open.spotify.com/user/{}",
    "LinkedIn": "https://www.linkedin.com/in/{}",
    "Twitch": "https://www.twitch.tv/{}",
    "Telegram": "https://t.me/{}",
}

def check_username(username):
    results = {}
    headers = {"User-Agent": "Mozilla/5.0"}

    print(f"\nChecking username: {username}\n")

    for platform, url in PLATFORMS.items():
        full_url = url.format(username)
        try:
            response = requests.get(full_url, headers=headers, timeout=5)
            if response.status_code == 200:
                results[platform] = "Taken"
                print(f"{platform}: Taken")
            elif response.status_code == 404:
                results[platform] = "Available"
                print(f"{platform}: Available")
            else:
                results[platform] = f"Unknown ({response.status_code})"
                print(f"{platform}: Unknown ({response.status_code})")
        except requests.exceptions.RequestException:
            results[platform] = "Error"
            print(f"{platform}: Error")

    return results

def save_results(username, results):
    with open(f"{username}_results.json", "w") as f:
        json.dump(results, f, indent=4)


if __name__ == "__main__":
    username = input("Enter the username to check: ").strip()
    results = check_username(username)
    save_results(username, results)
