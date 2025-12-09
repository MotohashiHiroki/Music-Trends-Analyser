import requests

class SpotifyClient:
    def __init__(self, client_id, client_secret):
        self.client_id = client_id
        self.client_secret = client_secret
        self.access_token = self.get_access_token()

    def get_access_token(self):
        url = "https://accounts.spotify.com/api/token"
        payload = {
            'grant_type': 'client_credentials'
        }
        headers = {
            'Authorization': f'Basic {self._encode_credentials()}',
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        response = requests.post(url, headers=headers, data=payload)
        response_data = response.json()
        return response_data['access_token']

    def _encode_credentials(self):
        import base64
        credentials = f"{self.client_id}:{self.client_secret}"
        return base64.b64encode(credentials.encode()).decode()

    def search_tracks(self, query, limit=10):
        url = f"https://api.spotify.com/v1/search"
        headers = {
            'Authorization': f'Bearer {self.access_token}'
        }
        params = {
            'q': query,
            'type': 'track',
            'limit': limit
        }
        response = requests.get(url, headers=headers, params=params)
        return response.json()

    def get_trending_tracks(self):
        # This method should be implemented to fetch trending tracks
        pass

    def get_track_details(self, track_id):
        url = f"https://api.spotify.com/v1/tracks/{track_id}"
        headers = {
            'Authorization': f'Bearer {self.access_token}'
        }
        response = requests.get(url, headers=headers)
        return response.json()