# tests/test_user_api.py
import json
from rest_framework.test import APIClient
from deepdiff import DeepDiff

def test_user_profile_golden():
    client = APIClient()
    response = client.get("/api/profile/")

    with open("tests/golden/user_profile.json") as f:
        golden = json.load(f)

    diff = DeepDiff(golden, response.json(), ignore_order=True)

    assert diff == {}, f"API response changed! Diff: {diff}"
