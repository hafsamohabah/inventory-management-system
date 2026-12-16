
from unittest.mock import patch
from cli import main


@patch("builtins.input", side_effect=["6"])
@patch("builtins.print")
def test_cli_exit(mock_print, mock_input):
    main()

    mock_print.assert_any_call("Exiting inventory system.")


@patch("cli.requests.get")
@patch("builtins.print")
def test_view_inventory(mock_print, mock_get):
    from cli import view_inventory

    mock_get.return_value.json.return_value = [
        {
            "id": 1,
            "name": "Organic Milk",
            "brand": "Brookside",
            "price": 250,
            "quantity": 30,
            "category": "Dairy"
        }
    ]

    mock_get.return_value.raise_for_status.return_value = None

    view_inventory()

    mock_get.assert_called_once()
@patch("cli.requests.post")
@patch("builtins.input", side_effect=[
    "Yoghurt", "Brookside", "123456789",
    "150", "10", "Dairy"
])
def test_add_product(mock_input, mock_post):
    from cli import add_product

    mock_post.return_value.json.return_value = {
        "message": "Product added"
    }

    add_product()

    mock_post.assert_called_once()


@patch("cli.requests.patch")
@patch("builtins.input", side_effect=["1", "1", "300"])
def test_update_product(mock_input, mock_patch):
    from cli import update_product

    mock_patch.return_value.json.return_value = {
        "message": "Product updated"
    }

    update_product()

    mock_patch.assert_called_once()


@patch("cli.requests.delete")
@patch("builtins.input", return_value="1")
def test_delete_product(mock_input, mock_delete):
    from cli import delete_product

    mock_delete.return_value.json.return_value = {
        "message": "Product deleted"
    }

    delete_product()

    mock_delete.assert_called_once()