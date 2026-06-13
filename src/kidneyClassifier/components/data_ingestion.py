import os
import zipfile
import gdown

from kidneyClassifier.entity.config_entity import DataIngestionConfig


class DataIngestion:
    def __init__(self, config: DataIngestionConfig):
        self.config = config

    def download_file(self):
        """
        Download dataset from Google Drive
        """

        dataset_url = self.config.source_URL
        zip_download_dir = self.config.local_data_file

        os.makedirs(os.path.dirname(zip_download_dir), exist_ok=True)

        file_id = dataset_url.split("/")[-2]

        prefix = "https://drive.google.com/uc?/export=download&id="

        gdown.download(
            prefix + file_id,
            zip_download_dir,
            quiet=False
        )

    def extract_zip_file(self):
        """
        Extract zip file
        """

        unzip_path = self.config.unzip_dir

        os.makedirs(unzip_path, exist_ok=True)

        with zipfile.ZipFile(
            self.config.local_data_file,
            "r"
        ) as zip_ref:

            zip_ref.extractall(unzip_path)