import numpy as np 
import yfinance as yf 
import pandas as pd 

pd.options.display.float_format = '{:.4%}'.format

#Date Range
end = pd.to_datetime('today').strftime('%Y-%m-%d')
start = end - pd.DateOffset(years=3)

tickers = ['JCI', 'TGT', 'CMCSA', 'CPB', 'MO', 'APA', 'MMC', 'JPM',
          'ZION', 'PSA', 'BAX', 'BMY', 'LUV', 'PCAR', 'TXT', 'TMO',
          'DE', 'MSFT', 'HPQ', 'SEE', 'VZ', 'CNP', 'NI', 'T', 'BA']



https://medium.com/@orenji.eirl/riskfolio-lib-portfolio-optimization-with-python-650c6223e8b1