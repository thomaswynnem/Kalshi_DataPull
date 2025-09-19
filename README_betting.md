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

# Kalshi Prediction Markets - Trading Data

## Dataset Description

Individual trade records for all qualifying markets from Kalshi prediction markets, collected from August 2023 to August 2025.

## Dataset Structure

- **Description**: Individual trade records for all qualifying markets
- **Filtering Criteria**: 
  - Status: "settled" (completed markets)
  - Trading Volume: > $10,000
  - Time Range: August 2023 - August 2025
- **Size**: ~5 million trades
- **Columns**: Trade details including price, volume, timestamp, market ticker, etc.

## Data Collection Process

1. **Rate Limiting**: 0.05s delays between API calls (20 requests/second limit)  
2. **Market Filtering**: Settled markets with >$10K trading volume  
3. **Trade Extraction**: Every single trade for each qualifying market  
4. **Time Period**: 2 years of data (Aug 2023 - Aug 2025)  

## Usage

```python
from datasets import load_dataset

# Load the dataset
dataset = load_dataset("thomaswmitch/kalshi-prediction-markets-betting")

# Access the data
data = dataset["train"]
```

## Related Datasets

- **Markets Metadata**: [thomaswmitch/kalshi-prediction-markets-markets](https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-markets)
- **Trading Data**: [thomaswmitch/kalshi-prediction-markets-betting](https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-betting)

## Citation

```bibtex
@dataset{kalshi_prediction_markets_betting_2025,
  title   = {Kalshi Prediction Markets Dataset - Betting},
  author  = {Mitchell, Thomas and Grainger, Will and Cunniff, Sean},
  year    = {2025},
  url     = {https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-betting},
  note    = {Kalshi prediction markets data, filtered to settled, high-volume markets between Aug 2023 and Aug 2025.}
}
```
