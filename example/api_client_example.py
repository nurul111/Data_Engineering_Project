import urllib.request
import json

API_URL = "http://127.0.0.1:5000/api/v1/product_performance"

def fetch_inventory_data():
    print(f"Attempting to connect to the Data Product API at:\n{API_URL}\n")

    try:
        #Send the HTTP GET request to the Flask server
        response = urllib.request.urlopen(API_URL)

        #Read and decode the raw response
        raw_data = response.read().decode('utf-8')

        #Parse the JSON payload into a Python dictionary
        parsed_json = json.loads(raw_data)

        #Display the results in a clean, professional format
        if parsed_json.get("status") == "success":
            print(f"Connection Successful! Retrieved {parsed_json['row_count']} product records.\n")

            print("Top 3 Products from the Gold Layer")
            for i, record in enumerate(parsed_json["data"][:3], 1):
                print(f"{i}. {record['Product_Name']} (Category: {record['Catagory']})")
                print(f"Average Price: ${record['Avg_Price']:.2f}")
                print(f"Total Sales Volume: {record['Total_Sales']} units")
                print(f"Customer Rating: {record['Category_Rating']:.1f} / 5.0")

            print("Tip: This JSON payload can now be automatically ingested into")
            print("A downstream Pandas dataframe, a React web app, or a PowerBI dashboard!")

        else:
            print(f"API returned an internal error: {parsed_json.get('message')}")

    except urllib.error.URLError as e:
        print("Connection Failed.")
        print("Did you forget to start the Flask API in your main Jupyter Notebook?")
        print(f"Technical Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_inventory_data()
