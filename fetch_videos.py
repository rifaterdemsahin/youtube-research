#!/usr/bin/env python3
"""
Syncs YouTube videos and playlists for Rifat Erdem Sahin (info@pexabo.com)
using Google API Key retrieved from Azure Key Vault (dp-kv-deliverypilot).
"""

import subprocess
import json
import urllib.request
import urllib.parse
import os

def get_secret(name, vault_name="dp-kv-deliverypilot"):
    cmd = ['az', 'keyvault', 'secret', 'show', '--vault-name', vault_name, '--name', name, '--query', 'value', '-o', 'tsv']
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise Exception(f"Failed to get secret {name}: {res.stderr}")
    return res.stdout.strip()

def main():
    print("Connecting to Azure Key Vault: dp-kv-deliverypilot...")
    key = get_secret('GOOGLE-SEARCH-API-KEY')
    channel_id = 'UCSJyG3bTM7lnjMIZcV8C4OQ'
    
    print(f"Fetching playlists for channel {channel_id}...")
    url = f'https://www.googleapis.com/youtube/v3/playlists?part=snippet,contentDetails&channelId={channel_id}&maxResults=50&key={key}'
    with urllib.request.urlopen(url) as resp:
        playlists = json.loads(resp.read().decode('utf-8')).get('items', [])

    videos_dict = {}

    for pl in playlists:
        pl_id = pl['id']
        pl_title = pl['snippet']['title']
        url = f'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet,contentDetails&playlistId={pl_id}&maxResults=50&key={key}'
        with urllib.request.urlopen(url) as resp:
            items = json.loads(resp.read().decode('utf-8')).get('items', [])
            for item in items:
                snip = item['snippet']
                vid_id = snip.get('resourceId', {}).get('videoId')
                if not vid_id or snip.get('title') == 'Private video':
                    continue
                if vid_id not in videos_dict:
                    videos_dict[vid_id] = {
                        'id': vid_id,
                        'title': snip.get('title', ''),
                        'description': snip.get('description', ''),
                        'publishedAt': snip.get('publishedAt', ''),
                        'thumbnail': snip.get('thumbnails', {}).get('high', {}).get('url') or snip.get('thumbnails', {}).get('medium', {}).get('url', ''),
                        'playlists': [pl_title],
                        'url': f'https://www.youtube.com/watch?v={vid_id}'
                    }
                else:
                    if pl_title not in videos_dict[vid_id]['playlists']:
                        videos_dict[vid_id]['playlists'].append(pl_title)

    # Add channel uploads
    uploads_pl = 'UUSJyG3bTM7lnjMIZcV8C4OQ'
    url = f'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet,contentDetails&playlistId={uploads_pl}&maxResults=50&key={key}'
    with urllib.request.urlopen(url) as resp:
        items = json.loads(resp.read().decode('utf-8')).get('items', [])
        for item in items:
            snip = item['snippet']
            vid_id = snip.get('resourceId', {}).get('videoId')
            if not vid_id or snip.get('title') == 'Private video':
                continue
            if vid_id not in videos_dict:
                videos_dict[vid_id] = {
                    'id': vid_id,
                    'title': snip.get('title', ''),
                    'description': snip.get('description', ''),
                    'publishedAt': snip.get('publishedAt', ''),
                    'thumbnail': snip.get('thumbnails', {}).get('high', {}).get('url') or snip.get('thumbnails', {}).get('medium', {}).get('url', ''),
                    'playlists': ['Channel Uploads'],
                    'url': f'https://www.youtube.com/watch?v={vid_id}'
                }
            else:
                if 'Channel Uploads' not in videos_dict[vid_id]['playlists']:
                    videos_dict[vid_id]['playlists'].append('Channel Uploads')

    all_ids = list(videos_dict.keys())
    print(f"Fetching detailed metadata for {len(all_ids)} videos...")

    for i in range(0, len(all_ids), 50):
        batch = all_ids[i:i+50]
        ids_str = ','.join(batch)
        url = f'https://www.googleapis.com/youtube/v3/videos?part=snippet,contentDetails,statistics&id={ids_str}&key={key}'
        with urllib.request.urlopen(url) as resp:
            v_data = json.loads(resp.read().decode('utf-8')).get('items', [])
            for v in v_data:
                v_id = v['id']
                if v_id in videos_dict:
                    videos_dict[v_id]['viewCount'] = v.get('statistics', {}).get('viewCount', '0')
                    videos_dict[v_id]['likeCount'] = v.get('statistics', {}).get('likeCount', '0')
                    videos_dict[v_id]['commentCount'] = v.get('statistics', {}).get('commentCount', '0')
                    videos_dict[v_id]['duration'] = v.get('contentDetails', {}).get('duration', '')
                    videos_dict[v_id]['tags'] = v.get('snippet', {}).get('tags', [])
                    videos_dict[v_id]['channelTitle'] = v.get('snippet', {}).get('channelTitle', '')

    video_list = list(videos_dict.values())
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'videos.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(video_list, f, indent=2, ensure_ascii=False)

    print(f"Successfully saved {len(video_list)} videos to {output_path}")

if __name__ == '__main__':
    main()
