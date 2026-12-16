# Inventory Management System

## Project Description

The Inventory Management System is a Python application developed using Flask. It allows employees of a retail business to manage products in their inventory.

The application supports adding, viewing, updating and deleting products. It also integrates with the OpenFoodFacts API to retrieve product information using a barcode or product name.

Inventory data is stored temporarily in a Python list.

## Technologies Used

- Python
- Flask
- Requests
- OpenFoodFacts API
- Pytest
- Git and GitHub

## Project Structure

```text
inventory-management-system/
│
├── app.py
├── inventory.py
├── external_api.py
├── cli.py
├── requirements.txt
├── README.md
│
└── tests/
    ├── test_api.py
    ├── test_cli.py
    └── test_external_api.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/hafsamohabah/inventory-management-system
cd inventory-management-system
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Start the Flask server

```bash
python app.py
```

The server runs at:

`http://127.0.0.1:5000`

### Start the CLI

Open another terminal, activate the virtual environment and run:

```bash
python cli.py
```

The CLI allows employees to:

1. View inventory.
2. Add products.
3. Update product prices or quantities.
4. Delete products.
5. Search for products using OpenFoodFacts.
6. Exit the application.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/inventory` | Retrieve all products |
| GET | `/inventory/<id>` | Retrieve a single product |
| POST | `/inventory` | Add a new product |
| PATCH | `/inventory/<id>` | Update a product |
| DELETE | `/inventory/<id>` | Delete a product |

## Product Data Format

Example JSON for adding a product:

```json
{
    "name": "Organic Milk",
    "brand": "Brookside",
    "barcode": "100000000001",
    "price": 250,
    "quantity": 30,
    "category": "Dairy"
}
```

## External API Integration

The application uses the OpenFoodFacts API to retrieve product information.

Users can:

- Search for products using a barcode.
- Search for products using a product name.
- View retrieved product details.
- Add retrieved products to their inventory by entering a selling price and stock quantity.

Official API documentation:

https://openfoodfacts.github.io/openfoodfacts-server/api/

## Testing

The project uses Pytest for automated testing.

Tests cover:

- Flask API endpoints.
- CLI functionality.
- External API interactions.
- Product retrieval and error handling.

To run the tests:

```bash
python -m pytest -v
```

## Data Storage

The application uses a Python list as simulated inventory storage. Product information is stored temporarily while the application is running. Data is reset when the application restarts.

## Author

Hafsa Mohammed 
