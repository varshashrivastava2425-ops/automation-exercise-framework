"""Data loader for test data"""
import csv
import json
from typing import List, Dict
from pathlib import Path
from utils.logger import logger


class DataLoader:
    """Load test data from CSV and JSON files"""

    @staticmethod
    def load_csv(file_path: str) -> List[Dict]:
        """Load data from CSV file"""
        data = []
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    data.append(row)
            logger.info(f"Loaded {len(data)} rows from {file_path}")
        except FileNotFoundError:
            logger.error(f"File not found: {file_path}")
        return data

    @staticmethod
    def load_json(file_path: str) -> Dict:
        """Load data from JSON file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
            logger.info(f"Loaded JSON data from {file_path}")
            return data
        except FileNotFoundError:
            logger.error(f"File not found: {file_path}")
            return {}

    @staticmethod
    def save_csv(file_path: str, data: List[Dict]):
        """Save data to CSV file"""
        if not data:
            logger.warning("No data to save")
            return

        keys = data[0].keys()
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=keys)
                writer.writeheader()
                writer.writerows(data)
            logger.info(f"Saved {len(data)} rows to {file_path}")
        except Exception as e:
            logger.error(f"Error saving CSV: {e}")