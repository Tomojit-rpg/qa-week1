import json


def validate_order(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        assert data["status"] == "paid", "Status is not paid"
        assert len(data["items"]) > 0, "Items list is empty"

        for item in data["items"]:
            assert item["price"] > 0, "Item price must be greater than 0"

        print("PASS:", data["order_id"], "all checks ok")

    except FileNotFoundError:
        print("ERROR: File not found ->", file_path)
    except json.JSONDecodeError:
        print("ERROR: JSON file is in the wrong format")
    except KeyError as e:
        print("ERROR: Required key is missing ->", e)
    except AssertionError as e:
        print("FAIL:", e)


validate_order("sample.json")