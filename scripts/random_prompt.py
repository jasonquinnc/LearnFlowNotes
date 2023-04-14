import random

def build_topics():
    categories = [
        "web2 usability", "web3 protocol", "study technique", "automation", "bot experiment"
    ]
    verbs = ["map", "prototype", "debug", "document", "practice"]
    objects = ["a tiny CLI", "a thought log", "an onboarding flow", "a checklist", "a reflection entry"]

    return categories, verbs, objects


def sample_prompt():
    categories, verbs, objects = build_topics()
    return f"{random.choice(verbs)} {random.choice(objects)} related to {random.choice(categories)}."


if __name__ == "__main__":
    print("Run this script to surface a fresh study prompt.")
