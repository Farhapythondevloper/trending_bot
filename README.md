# trending_bot
HOW TO RUN THE PROJECT

## Clone the repository
git clone https://github.com/Farhapythondevloper/trending_bot.git
cd trending_bot
Create virtual environment (recommended)

## Windows:
python -m venv venv
venv\Scripts\activate

## Mac/Linux:
python3 -m venv venv
source venv/bin/activate

## Install dependencies
pip install -r requirements.txt
(Optional) Setup environment variables
If .env file is required:
Create .env file in project root
Add required API keys or configuration values
Run test connection (optional)
python test_connection.py
Run the trading bot

## MARKET ORDER:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## LIMIT ORDER:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000

## Check logs
All logs are stored in:
logs/trading.log

## View logs:

Windows:
type logs\trading.log

Mac/Linux:
cat logs/trading.log

## EXPECTED OUTPUT

Order placed successfully
Order ID generated
Status: NEW or FILLED
Logs updated in trading.log

## NOTES

MARKET orders execute immediately
LIMIT orders stay pending until price matches
Logs help in debugging and tracking orders
