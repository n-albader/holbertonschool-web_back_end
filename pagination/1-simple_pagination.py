#!/usr/bin/env python3
"""Provides a server class for simple pagination."""

import csv
from typing import List


def index_range(page: int, page_size: int) -> tuple:
    """Return the start and end indexes for a given page."""
    start = (page - 1) * page_size
    end = start + page_size
    return (start, end)


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server with an empty dataset cache."""
        self.__dataset = None

    def dataset(self) -> List[List[str]]:
        """Load and cache the dataset, excluding the CSV header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8") as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def get_page(
        self, page: int = 1, page_size: int = 10
    ) -> List[List[str]]:
        """Return the requested page of the dataset."""
        assert isinstance(page, int) and page > 0
        assert isinstance(page_size, int) and page_size > 0

        dataset = self.dataset()

        start, end = index_range(page, page_size)

        return dataset[start:end]
