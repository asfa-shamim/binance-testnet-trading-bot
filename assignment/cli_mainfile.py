import os
import argparse
import logging
from client import BinanceClient
from order import place_order
from validator import validate_input
from logging_config import setup_logging

setup_logging()

API_KEY = "your_testnet_APIkey"
API_SECRET = "your_testnet_Secretkey"

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_input(args.symbol, args.side, args.type, args.quantity, args.price)

        client = BinanceClient(API_KEY, API_SECRET).get_client()

        print("Placing order...")
        logging.info(f"Order Request: {vars(args)}")

        response = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        logging.info(f"Order Response: {response}")

        if "error" in response:
            print("❌ Order Failed:", response["error"])
        else:
            print("✅ Order Success")
            print("Order ID:", response.get("orderId"))
            print("Status:", response.get("status"))
            print("Executed Qty:", response.get("executedQty"))

    except Exception as e:
        logging.error(str(e))
        print("❌ Error:", str(e))

if __name__ == "__main__":
    main()