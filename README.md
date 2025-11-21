# Power BI Dashboard Scraper

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Status](https://img.shields.io/badge/status-active-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A professional browser automation tool designed to scrape structured data from complex **Power BI dashboards**, with robust filtering logic and modular architecture.

## ✨ Key Features

- 🔄 **Dynamic Filter Handling**: Automatically applies the `2025` year filter every time the tool is launched, regardless of the dashboard state.
- ♻️ **Filter Reset per Category**: When iterating through categories or tiles, previously applied filters are removed to ensure **data accuracy and independence**.
- 🧭 **Intelligent Navigation**: Modular navigation logic allows the scraper to move between report pages, drill-throughs, and visual elements.
- 📊 **Structured Table Extraction**: Data tables are detected and extracted into structured formats (e.g., CSV).
- 🔧 **Multiple Parsing Modes**: Supports customizable modes for different scraping strategies.
- 🧱 **Modular Architecture**: Clean separation of concerns with modules for browser control, filtering, navigation, and data handling.

## 🧩 Project Structure

```
power-bi-scarper/
├── core/
│   ├── browser.py       # Browser launch, page handling
│   ├── navigation.py    # Page and dashboard navigation
│   ├── filter.py        # Filter application/removal (e.g., year)
│   ├── table.py         # Data table parsing
│   └── modes.py         # Execution modes and strategies
├── config.py            # Configurable constants
├── main.py              # Entry point
└── requirements.txt     # Dependencies
```

## 🚀 Installation

```bash
git clone https://github.com/yourusername/power-bi-scarper.git
cd power-bi-scarper
pip install -r requirements.txt
playwright install
```

## ⚙️ Usage

```bash
python main.py
```

- The tool will launch a browser instance (non-headless by default).
- Navigates to a Power BI dashboard.
- Applies the **2025** year filter programmatically.
- Iterates through categories, resetting filters each time.
- Extracts data into structured files.

## 📌 Notes

- Designed for authenticated and publicly accessible dashboards.
- The filtering system uses **precise DOM targeting** and is tested on dashboards with complex multi-level filters.

## 📄 License

MIT License

---

Created by a beginner Python developer with a focus on robust logic and real-world automation.  
Explore more smart tools at [gptonline.ai](https://gptonline.ai/)
