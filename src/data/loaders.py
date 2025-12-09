from typing import Any, Dict
import requests

def load_spotify_data(endpoint: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
    """Spotify APIからデータを取得する関数"""
    base_url = "https://api.spotify.com/v1/"
    headers = {
        "Authorization": "Bearer YOUR_SPOTIFY_ACCESS_TOKEN"
    }
    response = requests.get(base_url + endpoint, headers=headers, params=params)
    response.raise_for_status()
    return response.json()

def load_ytm_data(endpoint: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
    """YouTube Music APIからデータを取得する関数"""
    base_url = "https://youtube.googleapis.com/youtube/v3/"
    headers = {
        "Authorization": "Bearer YOUR_YTM_ACCESS_TOKEN"
    }
    response = requests.get(base_url + endpoint, headers=headers, params=params)
    response.raise_for_status()
    return response.json()