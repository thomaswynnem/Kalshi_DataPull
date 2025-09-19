---
license: mit
task_categories:
- other
language:
- en
tags:
- prediction-markets
- kalshi
- betting
- trading
- economics
size_categories:
- 1M<n<10M
---

# Kalshi Prediction Markets - Market Metadata

## Dataset Description

Metadata for prediction markets that have settled with defined outcomes from Kalshi prediction markets, collected from August 2023 to August 2025.

## Dataset Structure

- **Description**: Metadata for prediction markets that have settled with defined outcomes
- **Filtering Criteria**: 
  - Status: "settled" (completed markets)
  - Trading Volume: > $10,000
  - Time Range: August 2023 - August 2025
- **Size**: ~10,000 markets
- **Columns**: Market metadata including title, ticker, result, volume, etc.

## Data Collection Process

1. **Rate Limiting**: 0.05s delays between API calls (20 requests/second limit)  
2. **Market Filtering**: Settled markets with >$10K trading volume  
3. **Trade Extraction**: Every single trade for each qualifying market  
4. **Time Period**: 2 years of data (Aug 2023 - Aug 2025)  

## Usage

```python
from datasets import load_dataset

# Load the dataset
dataset = load_dataset("thomaswmitch/kalshi-prediction-markets-markets")

# Access the data
data = dataset["train"]
```

## Related Datasets

- **Markets Metadata**: [thomaswmitch/kalshi-prediction-markets-markets](https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-markets)
- **Trading Data**: [thomaswmitch/kalshi-prediction-markets-betting](https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-betting)

## Citation

```bibtex
@dataset{kalshi_prediction_markets_markets_2025,
  title   = {Kalshi Prediction Markets Dataset - Markets},
  author  = {Mitchell, Thomas and Grainger, Will and Cunniff, Sean},
  year    = {2025},
  url     = {https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-markets},
  note    = {Kalshi prediction markets data, filtered to settled, high-volume markets between Aug 2023 and Aug 2025.}
}
```
