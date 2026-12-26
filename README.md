# Video Game Sales Analysis

An exploratory data analysis project investigating the global video game market, focusing on sales performance, platform trends, genre popularity, and regional differences. Developed using **Python, Pandas, Jupyter Notebook, and Microsoft Excel**.

## Project Overview

The video game industry is a competitive global market in which commercial performance varies across platforms, genres, release periods, and geographical regions.

This project explores historical video game sales data to identify market trends, compare platform performance, and investigate differences in consumer preferences across regions.

The analysis combines Python-based data processing and exploration with Excel-based data visualization and reporting.

## Objectives & Research Questions

The project aims to answer the following questions:

1. **Which titles sold the most worldwide?**
   - Identify the best-selling video game titles based on global sales.

2. **Which year had the highest sales? Is the industry growing over time?**
   - Aggregate sales by release year.
   - Identify the years with the highest sales.
   - Examine historical sales trends to assess industry growth.

3. **Do any consoles seem to specialize in a particular genre?**
   - Identify the best-selling genre for each console.
   - Compare genre sales across different platforms.
   - Investigate the distribution of genre sales within individual consoles.

4. **What titles are popular in one region but flop in another?**
   - Compare sales across North America, Japan, PAL regions, and other markets.
   - Identify titles with substantial regional sales differences.
   - Investigate geographical variations in video game popularity.

## Dataset

**Source:** [Kaggle – Video Game Sales 2024](https://www.kaggle.com/datasets/asaniczka/video-game-sales-2024)  
**Dataset author:** ASANICZKA  
**File:** `vgchartz-2024.csv`

The dataset contains video game sales information, including titles, platforms, genres, release dates, and regional sales figures.

Relevant variables include:

| Variable | Description |
|---|---|
| `title` | Video game title |
| `console` | Gaming platform |
| `genre` | Video game genre |
| `release_date` | Game release date |
| `global_sales` | Global sales |
| `na_sales` | North American sales |
| `jp_sales` | Japanese sales |
| `pal_sales` | PAL region sales |
| `other_sales` | Sales in other regions |

Additional derived variables, such as `release_year` and `total_sales`, are used where necessary for aggregation and comparison.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning, manipulation, grouping, and aggregation |
| NumPy | Numerical operations |
| Jupyter Notebook | Documenting and executing the analysis |
| Microsoft Excel | Data visualization and graphical reporting |
| Git & GitHub | Version control and project documentation |

**Note:** Visualizations are created exclusively in Microsoft Excel rather than using Python plotting libraries.

## Project Structure

```text
Video_Game_Sales_Analysis/
├── charts_and_visualization/
├── data/
│   ├── extracted/
│   ├── processed/
│   │   └── Questions_data/
│   └── raw/
├── notebooks/
├── reports/
└── scripts/
```

## Installation & Usage

### Prerequisites

- Python 3.x
- Git
- Jupyter Notebook

### 1. Clone the repository

```bash
git clone https://github.com/jeanlu2/Video_Game_Sales_Analysis.git
```

### 2. Navigate to the project directory

```bash
cd Video_Game_Sales_Analysis
```

### 3. Create a virtual environment (optional)

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open `notebooks/data_cleaning_and_analysis.ipynb` and execute the analysis cells.

## Requirements

The project uses the following Python libraries:

- pandas
- numpy
- jupyter

Install all dependencies using the provided `requirements.txt` file.

## Limitations

- The analysis is based on the sales figures available in the source dataset.
- Regional sales comparisons describe differences in recorded commercial performance, not necessarily differences in consumer preferences alone.
- A genre being the best-selling category on a console does not automatically establish that the console specializes in that genre.
- Historical sales figures do not necessarily reflect current market conditions.
- Aggregating games by title alone may combine sales across different platforms or editions of the same game.
