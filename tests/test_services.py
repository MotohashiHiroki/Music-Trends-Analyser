import pytest
from src.services.spotify_client import SpotifyClient
from src.services.ytm_client import YTMClient

def test_spotify_client_initialization():
    client = SpotifyClient(client_id='test_id', client_secret='test_secret')
    assert client is not None
    assert client.client_id == 'test_id'

def test_ytm_client_initialization():
    client = YTMClient(api_key='test_api_key')
    assert client is not None
    assert client.api_key == 'test_api_key'

def test_spotify_data_retrieval(mocker):
    client = SpotifyClient(client_id='test_id', client_secret='test_secret')
    mock_response = {'tracks': [{'name': 'Test Track', 'popularity': 100}]}
    mocker.patch('src.services.spotify_client.requests.get', return_value=mock_response)
    
    data = client.get_trending_tracks()
    assert len(data['tracks']) > 0
    assert data['tracks'][0]['name'] == 'Test Track'

def test_ytm_data_retrieval(mocker):
    client = YTMClient(api_key='test_api_key')
    mock_response = {'tracks': [{'name': 'Test Track YTM', 'popularity': 90}]}
    mocker.patch('src.services.ytm_client.requests.get', return_value=mock_response)
    
    data = client.get_trending_tracks()
    assert len(data['tracks']) > 0
    assert data['tracks'][0]['name'] == 'Test Track YTM'