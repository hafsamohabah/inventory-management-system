
from unittest.mock import patch, Mock
from external_api import search_product, search_product_by_name


@patch("external_api.requests.get")
def test_search_product(mock_get):
    mock_response = Mock()

    mock_response.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Organic Milk",
            "brands": "Brookside",
            "categories": "Dairy"
        }
    }

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = search_product("123456789")

    assert result["name"] == "Organic Milk"
    assert result["brand"] == "Brookside"


@patch("external_api.requests.get")
def test_search_product_by_name(mock_get):
    mock_response = Mock()

    mock_response.json.return_value = {
        "products": [
            {
                "product_name": "Organic Milk",
                "brands": "Brookside",
                "code": "123456789"
            }
        ]
    }

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = search_product_by_name("Organic Milk")

    assert len(result) == 1
    assert result[0]["name"] == "Organic Milk"


@patch("external_api.requests.get")
def test_product_not_found(mock_get):
    mock_response = Mock()

    mock_response.json.return_value = {"status": 0}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = search_product("000000000")

    assert result is None
