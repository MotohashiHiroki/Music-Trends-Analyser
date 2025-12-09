import requests

class YTMClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://youtube.googleapis.com/youtube/v3"

    def get_trending_videos(self, region_code="JP", max_results=10):
        url = f"{self.base_url}/videos"
        params = {
            "part": "snippet,contentDetails,statistics",
            "chart": "mostPopular",
            "regionCode": region_code,
            "maxResults": max_results,
            "key": self.api_key
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def search_videos(self, query, max_results=10):
        url = f"{self.base_url}/search"
        params = {
            "part": "snippet",
            "q": query,
            "maxResults": max_results,
            "key": self.api_key
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()