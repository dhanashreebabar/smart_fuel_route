# Smart Fuel Route API

A Django-based application that helps optimize fuel costs by finding the most economical fuel stations along your route. Whether you're planning a long road trip or managing a fleet of vehicles, this API calculates the best fueling strategy to save money while ensuring you don't run out of gas.

## Features

- **Fuel Price Lookup**: Get real-time fuel prices from stations across different locations
- **Route Optimization**: Find the cheapest fuel stations along your planned route
- **Cost Analysis**: Calculate total fuel costs based on your vehicle's fuel consumption
- **Geocoding Support**: Automatically locate fuel stations using address-to-coordinates conversion
- **Distance Calculation**: Compute distances between locations for accurate route planning

## Getting Started

### Prerequisites

Make sure you have Python 3.x installed on your system.

### Installation

1. **Clone the repository** 
    git clone ...
    cd smart_fuel_route

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - On Windows: `.venv\Scripts\activate`
   - On macOS/Linux: `source .venv/bin/activate`

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up your environment variables**:
   Create a `.env` file in the project root with any required API keys or configuration.

### Running the Application

1. **Apply database migrations**:
   ```bash
   python manage.py migrate
   ```

2. **Import fuel price data** (if starting fresh):
   ```bash
   python manage.py fuel_price_imports
   ```

3. **Geocode fuel stations**:
   ```bash
   python manage.py geocode_stations
   ```

4. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://localhost:8000/`.

## Project Structure

```
smart_fuel_route/
├── routing/                 # Main app with core logic
│   ├── models.py           # Database models
│   ├── views.py            # API endpoints
│   ├── serializers.py      # Data serialization
│   ├── services/           # Business logic
│   │   ├── fuel_optimizer_service.py
│   │   ├── fuel_cost_service.py
│   │   ├── location_distance_service.py
│   │   └── route_services.py
│   ├── management/commands/  # Custom management commands
│   └── migrations/         # Database migrations
├── smart_fuel_route/       # Django project configuration
├── data/                   # Sample data files
└── manage.py              # Django management script
```

## API Endpoints

The application provides RESTful endpoints for fuel routing operations. Check the `routing/urls.py` file for the complete list of available endpoints.

## Docker Support

The project includes Docker support for containerized deployment:

```bash
docker-compose up
```

## Testing

Run the test suite to verify everything is working correctly:

```bash
python manage.py test
```

## Data

Sample fuel price data is provided in `data/fuel-prices-for-be-assessment.csv`. You can use this to populate your database during development and testing.

## Contributing

Feel free to fork this project, make improvements, and submit pull requests. We're open to suggestions and enhancements!

## License

This project is available for use as per the terms defined in your organization.




