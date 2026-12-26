#!/usr/bin/env python3
"""Update the topics of a school document in MongoDB."""


def update_topics(mongo_collection, name, topics):
    """Update the topics of all schools matching the given name."""
    mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )
