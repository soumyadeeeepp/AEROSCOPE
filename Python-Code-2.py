import http.client
import json
import mysql.connector
from datetime import datetime

username=str(input("Enter your user name:"))
passcode=str(input("Enter your MYSQL passcode:"))
key=str(input("Enter your API key(It should be from Aviation Stack):"))
loop="yes"

def connection_of_database():
    connection=mysql.connector.connect(
        host="localhost",
        user=username,     
        password=passcode, 
        database="flight_data"     
    )
    return connection

def finding_of_flightdata(flight_number):
    api_key =key
    conn=http.client.HTTPSConnection("api.aviationstack.com")
    endpoint=f"/v1/flights?access_key={api_key}&flight_iata={flight_number}"
    conn.request("GET",endpoint)
    response=conn.getresponse()
    if (response.status==200):
        data=json.loads(response.read().decode())
        if (data and data.get("data")):
            return data["data"][0]
        else:
            print("Flight not found.")
            return None
    else:
        print("Failed to retrieve flight data.")
        return None
    
def saving_of_details(connection,flight_number,data):
    cursor=connection.cursor()
    query="""
    INSERT INTO flights (flight_number,latitude,longitude,altitude,speed,departure,arrival,status)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """
    live_data=data.get("live")
    arrival_data=data.get("arrival",{})
    departure_data=data.get("departure",{})
    latitude=live_data.get("latitude") if live_data else None
    longitude=live_data.get("longitude") if live_data else None
    altitude=live_data.get("altitude") if live_data else None
    speed=live_data.get("speed_horizontal") if live_data else None
    departure=departure_data.get("airport") or "Unknown"
    arrival=arrival_data.get("airport") or "Unknown"
    status=data.get("flight_status") or "Unknown"
    values=(flight_number,latitude,longitude,altitude,speed,departure,arrival,status)
    cursor.execute(query,values)
    connection.commit()
    print("Flight data saved.")
    
def show_latest_flight_status(connection,flight_number):
    cursor=connection.cursor(dictionary=True)
    query="SELECT * FROM flights WHERE flight_number=%s ORDER BY timestamp DESC LIMIT 1"
    cursor.execute(query,(flight_number,))
    latest_data=cursor.fetchone()
    if latest_data:
        print(f"Latest Flight Status:{latest_data['status']}")
        print(f"Flight Number: {latest_data['flight_number']}")
        print(f"Departure: {latest_data['departure']}")
        print(f"Arrival: {latest_data['arrival']}")
        print(f"Status: {latest_data['status']}")
        if (f"{latest_data['status']}"=="active" or f"{latest_data['status']}"=="scheduled"):
            print(f"Latitude: {latest_data['latitude']}")
            print(f"Longitude: {latest_data['longitude']}")
            print(f"Altitude: {latest_data['altitude']} m")
            print(f"Speed: {latest_data['speed']} km/h")
        else:
            print("The flight has landed/is scheduled/or is not currently en-route.")
        print(f"Timestamp: {latest_data['timestamp']}")
    else:
        print("No flight data found.")
connection=connection_of_database()

while (loop=="yes" or loop=="YES" or loop=="Yes"):
     flight_number=input("Enter the flight number: ")
     flight_data=finding_of_flightdata(flight_number)
     if flight_data:
         saving_of_details(connection,flight_number,flight_data)
         show_latest_flight_status(connection,flight_number)
     print("              *******************************************************************************************")
     loop=(input("Do you want to search for another flight[Yes/No]:"))
connection.close()
