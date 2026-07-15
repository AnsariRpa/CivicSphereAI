from google.cloud import storage

from app.config.settings import settings
from app.adk.tools.base_tool import BaseTool


class StorageTool(BaseTool):

    def __init__(self):
        self.client = storage.Client()
        self.bucket = self.client.bucket(settings.BUCKET_NAME)

    def execute(self, blob_name: str):
        blob = self.bucket.blob(blob_name)
        return blob.download_as_text()

    def list_files(self):
        return [blob.name for blob in self.client.list_blobs(settings.BUCKET_NAME)]