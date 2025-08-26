# Climate Risk AI

A Python project for collecting and analyzing climate and air quality data to assess environmental risks.

## Project Structure

```
climate-risk-ai/
│── data/                  # Store datasets
│── notebooks/            # Jupyter notebooks for analysis
│── src/                  # Source code
│   ├── fetch_data.py     # Weather data collection
│   ├── fetch_aqi.py      # Air Quality Index data collection
│   └── preprocess.py     # Data preprocessing utilities
├── requirements.txt      # Project dependencies
└── main.py              # Entry point
```

## Features

- Real-time weather data collection using Open-Meteo API
- Air Quality Index (AQI) monitoring using WAQI API
- Data preprocessing and cleaning utilities
- CSV storage for historical data analysis

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows:
```powershell
.\venv\Scripts\Activate.ps1
```
- Linux/Mac:
```bash
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. (Optional) Set up environment variables:
```bash
# Windows PowerShell
$env:WAQI_API_TOKEN="your-api-token"

# Linux/Mac
export WAQI_API_TOKEN="your-api-token"
```

## Usage

1. Fetch current weather data:
```bash
python src/fetch_data.py
```

2. Fetch Air Quality Index:
```bash
python src/fetch_aqi.py
```

3. Run the complete pipeline:
```bash
python main.py
```

The collected data will be stored in the `data/` directory as CSV files:
- `current_weather.csv`: Weather measurements
- `aqi_data.csv`: Air Quality Index data

## Data Sources

- Weather data: [Open-Meteo API](https://open-meteo.com/)
- Air Quality data: [World Air Quality Index](https://waqi.info/)

## Contributing

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.
