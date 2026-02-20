import os
import io
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from src.utils.helpers import get_google_credentials

def download_new_cvs():
    creds = get_google_credentials()
    service = build('drive', 'v3', credentials=creds)

    # Use only the ID string from your URL
    folder_id = '1v9M1BSkD2BNvIQx2mt42XC1XJqTkCfxpliqQmj4M0CoZDBf-cYi2bIJI8W-Ug8ymsRQUAJwu' 
    local_dir = "data/resumes"

    if not os.path.exists(local_dir):
        os.makedirs(local_dir)

    results = service.files().list(
        q=f"'{folder_id}' in parents and trashed = false",
        fields="files(id, name)"
    ).execute()
    
    items = results.get('files', [])

    if not items:
        print("No files found in Google Drive folder.")
        return

    for item in items:
        file_id = item['id']
        file_name = item['name']
        local_path = os.path.join(local_dir, file_name)

        if not os.path.exists(local_path):
            print(f"Downloading: {file_name}")
            request = service.files().get_media(fileId=file_id)
            with io.FileIO(local_path, 'wb') as fh:
                downloader = MediaIoBaseDownload(fh, request)
                done = False
                while done is False:
                    status, done = downloader.next_chunk()