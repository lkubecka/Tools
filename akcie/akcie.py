import yfinance as yf
import matplotlib.pyplot as plt

# Define tickers (adjusting for Yahoo formats)
tickers = {
    'TMO': 'TMO',
    'S&P 500': '^GSPC',
   # 'ASML': 'ASML',
    #'NVDA': 'NVDA',
    #'CSF': 'CSF',
    #'AIR': 'AIR.PA',       # Airbus (Paris)
    'KOMB': 'KOMB.PR'      # Komerční banka (Prague); use 'KOMB.CZ' if this fails
}

start_date = '2024-06-01'
end_date = '2025-06-10'

# Download data
data = yf.download(list(tickers.values()), start=start_date, end=end_date)['Close']

# Normalize and rename columns
normalized_data = data / data.iloc[0] * 100
normalized_data.columns = tickers.keys()

# Plot
plt.figure(figsize=(14, 8))
for column in normalized_data.columns:
    plt.plot(normalized_data.index, normalized_data[column], label=column)

plt.title('Normalized Performance (Close Prices) - TMO, ASML, NVDA, CSF, AIR, KOMB, S&P 500')
plt.xlabel('Date')
plt.ylabel('Normalized Price (Base 100)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

print(data.head())
