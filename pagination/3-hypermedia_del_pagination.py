#!/usr/bin/env python3
"""Deletion-resilient hypermedia pagination."""

import csv
from typing import List, Dict, Optional, Any


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server with empty dataset caches."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List[str]]:
        """Load and cache the dataset, excluding the CSV header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8") as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List[str]]:
        """Return the dataset indexed by its original positions."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }

        return self.__indexed_dataset

    def get_hyper_index(
        self, index: Optional[int] = None, page_size: int = 10
    ) -> Dict[str, Any]:
        """Return a deletion-resilient page with pagination metadata."""
        if index is None:
            index = 0

        assert isinstance(index, int) and index >= 0
        assert isinstance(page_size, int) and page_size > 0

        indexed_dataset = self.indexed_dataset()
        dataset_length = len(self.dataset())

        assert index < dataset_length

        start_index = index
        data = []

        while len(data) < page_size and index < dataset_length:
            if index in indexed_dataset:
                data.append(indexed_dataset[index])

            index += 1

        return {
            "index": start_index,
            "next_index": index,
            "page_size": len(data),
            "data": data
        }
