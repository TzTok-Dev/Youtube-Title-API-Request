import requests
import json
import sys

def fetch_id(Handle, userKey):
    url = "https://www.googleapis.com/youtube/v3/channels"
    response = requests.get(url, params={
        "part": "id",
        "forHandle": Handle,
        "key": userKey
        })
    response.raise_for_status()
    return response.json()

def fetch_videos(PlaylistHandle, userKey):
    url = "https://www.googleapis.com/youtube/v3/playlistItems"
    response = requests.get(url, params={
        "part": "snippet",
        "playlistId": PlaylistHandle,
        "maxResults": sys.argv[2],
        "key": userKey
    })
    print(playlistid)
    response.raise_for_status()
    return response.json()


userId = sys.argv[3]
channelid = fetch_id(sys.argv[1], userId)["items"][0]["id"]
playlistid = "UU" + channelid[2:]
title = fetch_videos(playlistid, userId)
for i in range(int(sys.argv[2])):
    print(title["items"][i]["snippet"]["title"])
