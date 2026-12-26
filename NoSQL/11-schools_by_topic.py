#!/usr/bin/env python3
"""Find schools by topic in a MongoDB collection."""


def schools_by_topic(mongo_collection, topic):
    """Return schools that contain the specified topic."""
    return list(mongo_collection.find({"topics": topic}))
