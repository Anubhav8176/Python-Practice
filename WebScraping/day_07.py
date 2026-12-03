# Crypto Price Tracker with Graphs
# Step 1: Fetch the data from the api 
# Step 2: Store that data into a readable JSON format
# Step 3: Prices should update automatically everyday
# Step 3: Use the data for plotting the graph

import csv, os, requests
import matplotlib.pyplot as plt
from datetime import datetime

BASE_URL = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=inr&per_page=10"
API_KEY = "CG-XDZA7E8EvoXepDhGGhQzXXAc"
FILENAME = "crypto.csv"

def save_to_csv(data):
	try:
		with open(FILENAME, "a", encoding="utf-8") as file:
			writer = csv.writer(file)
			for coin in data:
				writer.writerow([coin["timestamp"], coin["name"], coin["price"]])
			print(f"Data saved successfully {data}")
	except Exception as e:
		print(f"Failed to save the data {e}")

def get_the_data():
	try:
		response = requests.get(BASE_URL)
		response.raise_for_status()
	except Exception as e:
		print("Failed to fetch the data")

	crypto = response.json()
	coins_to_save = [] 
	for coin in crypto:
		temp = {}
		temp["timestamp"] = response.headers.get("Date")
		temp["price"] = coin.get("current_price", 0)
		temp["name"] = coin.get("name", "Unknown")
		coins_to_save.append(temp)

	save_to_csv(coins_to_save)
	make_the_plot()

def get_coin_data_from_csv(coin_name):
	daily_prices = {}
	with open(FILENAME, "r", encoding="utf-8") as file:
		reader = csv.reader(file)
		for row in reader:
			if not row:
				continue
			timestamp, name, price = row
			if name.lower() == coin_name.lower():
				day = datetime.strptime(timestamp, "%a, %d %b %Y %H:%M:%S GMT").date()
				daily_prices.setdefault(day, []).append(float(price))

	days = sorted(daily_prices)
	times = [datetime.combine(day, datetime.min.time()) for day in days]
	prices = [
		sum(daily_prices[day]) / len(daily_prices[day])
		for day in days
	]
	return times, prices

# Function to plot the graph for the prices of the crypto coins.
def make_the_plot():
	coin_name = input("Enter the coin whose changes you wanna track: ")

	times, prices = get_coin_data_from_csv(coin_name=coin_name)
	if not times:
		print(f"No price data found for {coin_name}.")
		return

	for t,p in zip(times, prices):
		print(t, p)

	plt.figure(figsize=(10, 5))
	plt.plot(times, prices, marker="o")
	plt.title(f"Average daily price of {coin_name}")
	plt.xlabel("Date")
	plt.ylabel("Average price (INR)")
	plt.grid(True)
	plt.gcf().autofmt_xdate()
	plt.tight_layout()
	plt.show()

def main():
	print("Welcome to the crypto price tracker!")
	option = int(input("Enter the option:\n1. Get the latest coin prices\n2. Show the price changes of coin.\n"))
	if option == 1:
		get_the_data()
		print("Coins prices fetched")
	elif option == 2:
		make_the_plot()

	print("Thank you!!")


if __name__ == "__main__":
	main()