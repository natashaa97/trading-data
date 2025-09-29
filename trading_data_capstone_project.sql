CREATE TABLE trading_data(
	id INT AUTO_INCREMENT PRIMARY KEY,
    pair VARCHAR(30),
    direction ENUM('BUY','SELL'),
    entry_price DECIMAL(10,5),
    exit_price DECIMAL(10,5),
    stop_loss DECIMAL(10,5),
    take_profit DECIMAL(10,5),
    lotsize DECIMAL(10,2),
    leverage INT,
    risk_reward DECIMAL(5,2),
    pips DECIMAL(10,2),
    profit_loss DECIMAL (10,2),
    status ENUM ('WIN','LOSS','BEP'),
    bias VARCHAR(50),
    date_open DATETIME,
    date_close DATETIME
);

INSERT INTO trading_data(
	pair,
    direction,
    entry_price,
    exit_price,
    stop_loss,
    take_profit,
    lotsize,
    leverage,
    risk_reward,
    pips,
    profit_loss,
    status,
    bias,
    date_open,
    date_close
) VALUES
('EURUSD','BUY',1.08500, 1.09000 , 1.08300 , 1.09200 , 3.00 , 100 , 2.50 , 55.00 , 1650.00 , 'WIN' , 'Bullish FVG' , '2025-09-10 09:00:00', '2025-09-10 14:45:00'),
('XAUUSD','SELL',1925.50 ,1931.00 , 1932.00 , 1915.00 , 2.00 , 200 , 1.80 , -55.00 , -1100.00 , 'LOSS' , 'Liquidity Grab Fail' , '2025-09-12 02:15:00' , '2025-09-12 05:00:00'),
('GBPUSD','SELL',1.27500 , 1.26900, 1.27800, 1.26800, 5.00, 100, 2.20, 60.00, 3000.00, 'WIN', 'Breaker Block', '2025-09-14 19:00:00', '2025-09-14 22:30:00'),
('USDJPY','BUY',147.85000, 147.85000, 147.60000, 148.30000, 2.50, 50, 3.00, 0.00, 0.00, 'BEP', 'Asian Session Range', '2025-09-16 08:10:00', '2025-09-16 10:00:00'),
('EURUSD','SELL',1.0800, 1.08980, 1.09100, 1.08300, 4.00, 100, 2.00, -18.00, -720.00, 'LOSS', 'Order Block Hunt', '2025-09-18 01:00:00', '2025-09-18 03:45:00');   


INSERT INTO trading_data(
	pair,
    direction,
    entry_price,
    exit_price,
    stop_loss,
    take_profit,
    lotsize,
    leverage,
    risk_reward,
    pips,
    profit_loss,
    status,
    bias,
    date_open,
    date_close
) VALUES
	('GBPUSD', 'BUY', 1.26500, 1.26850, 1.26300, 1.27000, 2.50, 100, 2.00, 35.00, 875.00, 'WIN', 'Fair Value Gap', '2025-09-03 10:00:00', '2025-09-03 15:00:00'),
	('XAUUSD', 'BUY', 1908.20, 1911.50, 1905.00, 1915.00, 4.00, 200, 2.50, 33.00, 1320.00, 'WIN', 'Order Block Break', '2025-09-04 09:20:00', '2025-09-04 12:10:00'),
	('EURUSD', 'SELL', 1.09000, 1.09220, 1.09350, 1.08600, 3.00, 100, 2.00, -22.00, -660.00, 'LOSS', 'Liquidity Grab', '2025-09-05 14:00:00', '2025-09-05 18:30:00'),
	('USDJPY', 'SELL', 148.20000, 147.95000, 148.45000, 147.70000, 2.00, 50, 3.00, 25.00, 500.00, 'WIN', 'Breaker Block', '2025-09-06 21:00:00', '2025-09-07 01:10:00'),
	('GBPUSD', 'SELL', 1.27250, 1.27600, 1.27800, 1.26800, 5.00, 100, 2.20, -35.00, -1750.00, 'LOSS', 'Failed OB', '2025-09-07 08:30:00', '2025-09-07 11:40:00'),
	('XAUUSD', 'SELL', 1920.00, 1920.00, 1922.00, 1915.00, 2.50, 100, 2.00, 0.00, 0.00, 'BEP', 'Range Market', '2025-09-08 12:00:00', '2025-09-08 14:15:00'),
	('EURUSD', 'BUY', 1.08300, 1.08700, 1.08150, 1.08950, 4.00, 200, 2.50, 40.00, 1600.00, 'WIN', 'Bullish OB', '2025-09-09 03:20:00', '2025-09-09 07:10:00'),
	('USDJPY', 'BUY', 147.60000, 147.45000, 147.30000, 148.10000, 3.00, 100, 2.50, -15.00, -450.00, 'LOSS', 'Liquidity Grab Fail', '2025-09-11 10:00:00', '2025-09-11 12:30:00'),
	('GBPUSD', 'SELL', 1.26850, 1.26650, 1.27100, 1.26350, 2.00, 100, 2.50, 20.00, 400.00, 'WIN', 'Breaker Confirmation', '2025-09-13 14:00:00', '2025-09-13 18:20:00'),
	('XAUUSD', 'BUY', 1910.00, 1907.50, 1905.00, 1917.00, 3.00, 200, 3.00, -25.00, -750.00, 'LOSS', 'Stop Hunt', '2025-09-15 06:00:00', '2025-09-15 09:10:00'),
	('EURUSD', 'BUY', 1.08450, 1.08450, 1.08250, 1.08800, 2.50, 100, 2.20, 0.00, 0.00, 'BEP', 'Consolidation', '2025-09-17 10:00:00', '2025-09-17 11:00:00'),
	('GBPUSD', 'BUY', 1.27000, 1.27380, 1.26850, 1.27500, 4.00, 100, 2.00, 38.00, 1520.00, 'WIN', 'Bullish OB', '2025-09-19 07:15:00', '2025-09-19 11:00:00'),
	('USDJPY', 'SELL', 148.00000, 148.40000, 148.50000, 147.50000, 5.00, 200, 2.50, -40.00, -2000.00, 'LOSS', 'Liquidity Sweep', '2025-09-20 02:30:00', '2025-09-20 05:45:00'),
	('XAUUSD', 'SELL', 1922.50, 1917.00, 1926.00, 1915.00, 2.00, 100, 3.00, 55.00, 1100.00, 'WIN', 'London Killzone', '2025-09-22 09:00:00', '2025-09-22 12:30:00'),
	('EURUSD', 'BUY', 1.08600, 1.09150, 1.08400, 1.09300, 3.00, 100, 2.80, 55.00, 1650.00, 'WIN', 'Liquidity Grab + FVG', '2025-09-23 13:00:00', '2025-09-23 16:45:00');


SELECT * FROM trading_data;

RENAME TABLE trading_data.trading_data TO trading_log;