<p align="center"><img src="assets/banner.svg" alt="AEROSCOPE: a flight tracking system made with Python, MySQL and the AviationStack API" width="100%"></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/MySQL-8-4479A1?style=flat-square&logo=mysql&logoColor=white" alt="MySQL 8">
  <img src="https://img.shields.io/badge/data-AviationStack%20API-0EA5E9?style=flat-square" alt="AviationStack API">
  <a href="https://soumyadeeeepp.github.io/AEROSCOPE/"><img src="https://img.shields.io/badge/website-live%20map-F59E0B?style=flat-square" alt="Website with live map"></a>
  <img src="https://img.shields.io/badge/license-MIT-22C55E?style=flat-square" alt="MIT license">
</p>

**AEROSCOPE** is a flight tracker written in Python. You type a flight number; it gets the flight's details from the [AviationStack](https://aviationstack.com) API, saves them in a MySQL table, and prints the latest saved status.

**[Open the AEROSCOPE website](https://soumyadeeeepp.github.io/AEROSCOPE/)**: paste your AviationStack API key to see flights that are in the air right now on a live map, and run the program's lookup in your browser.

---

## 🌐 The website

Paste a free [AviationStack API key](https://aviationstack.com/signup/free) and press **Start**.

| Part | What it does |
|---|---|
| ✈️ **Live map** | Shows the flights AviationStack lists as active (100 per request) on a dark world map. Click a plane or a row to see its route, altitude, speed and heading, and save it to the table. Between refreshes, each plane moves forward by its reported speed and heading, so the movement is an estimate. |
| 🐍 **Run the program** | An IDLE-style console that follows `Python-Code-2.py` step by step: flight number, lookup, "Flight data saved.", the latest status, and "Do you want to search for another flight?". |
| 🗄️ **Database** | The `flights` table built from the project's SQL code, starting with the 7 flights saved on 5 December 2024. Type SQL at the `mysql>` prompt, or download the table as a `.sql` file for MySQL. |

The browser has no MySQL server, so the website keeps the same `flights` table in the browser (with [sql.js](https://sql.js.org)) and runs the same INSERT and SELECT queries. Your key stays in your browser and is sent only to `api.aviationstack.com`. On the free plan you get 100 requests a month: starting, each refresh and each lookup use 1.

## 🐍 The Python program

```mermaid
flowchart LR
    A([Flight number]) --> B[AviationStack API]
    B --> C[(MySQL: flights table)]
    C --> D[Print the latest saved status]
    D --> E{Search another flight?}
    E -- Yes --> A
```

### Run it

1. Install [Python 3](https://www.python.org) and [MySQL](https://dev.mysql.com/downloads/).
2. Install the MySQL connector:
   ```bash
   pip install -r requirements.txt
   ```
3. Create the database and table:
   ```bash
   mysql -u root -p < flight_data.sql
   ```
4. (Optional) Load the 7 flights saved on 5 December 2024:
   ```bash
   mysql -u root -p flight_data < sample_data.sql
   ```
5. Run the program and answer its questions: your MySQL user name, MySQL passcode, AviationStack API key, then a flight number such as `AI112`.
   ```bash
   python Python-Code-2.py
   ```

### Example

A real lookup from 5 December 2024, shown with the corrected unit labels (passcode and key hidden):

```text
Enter your user name:root
Enter your MYSQL passcode:********
Enter your API key(It should be from Aviation Stack):********************************
Enter the flight number: AI112
Flight data saved.
Latest Flight Status:scheduled
Flight Number: AI112
Departure: Heathrow
Arrival: Indira Gandhi International
Status: scheduled
Latitude: 40.1195
Longitude: 49.7776
Altitude: 11887 m
Speed: 969 km/h
Timestamp: 2024-12-05 00:03:52
Do you want to search for another flight[Yes/No]:NO
```

## 🗄️ The database

```sql
CREATE DATABASE  flight_data;
USE flight_data;
CREATE TABLE  flights (
    id INT AUTO_INCREMENT PRIMARY KEY,
    flight_number VARCHAR(10) NOT NULL,
    latitude FLOAT,
    longitude FLOAT,
    altitude INT,
    speed INT,
    departure VARCHAR(100),
    arrival VARCHAR(100),
    status VARCHAR(20),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Every lookup adds one row. The program then reads back the newest row for that flight number:

```sql
SELECT * FROM flights WHERE flight_number=%s ORDER BY timestamp DESC LIMIT 1
```

## 📁 Files

| File | What it is |
|---|---|
| [`Python-Code-2.py`](Python-Code-2.py) | The program |
| [`flight_data.sql`](flight_data.sql) | The database and table (SQL code) |
| [`sample_data.sql`](sample_data.sql) | The 7 flights saved on 5 December 2024 |
| [`index.html`](index.html) | The website |
| [`requirements.txt`](requirements.txt) | The MySQL connector for Python |

## ⚠️ Limitations

- The free AviationStack plan allows 100 requests a month.
- AviationStack does not have a live position for every flight. Flights without one have no latitude, longitude, altitude or speed.
- The Python program works in the terminal and looks up one flight at a time.
- Every lookup adds a new row, so a flight you search twice appears twice.

## 📝 Changes in 2026

- **Program:** altitude and speed are now labelled `m` and `km/h`, the units AviationStack uses. The program printed `ft` and `knots` before. Nothing else changed.
- **Added:** the website, `flight_data.sql` and `sample_data.sql`.

## 🙌 Credits

Made by [@soumyadeeeepp](https://github.com/soumyadeeeepp).

Flight data: [AviationStack](https://aviationstack.com). Map: [Leaflet](https://leafletjs.com), tiles © [Esri](https://www.esri.com), HERE, Garmin, © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors. In-browser database: [sql.js](https://sql.js.org).

## 📄 License

[MIT](LICENSE)
