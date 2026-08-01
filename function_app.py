import logging
import azure.functions as func
import random
import datetime
import random
import pyodbc
import os

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)
#####  TASK 1 #####

#CONNECTING TO SERVER#
@app.route(route="task_1")
def task_1(req: func.HttpRequest) -> func.HttpResponse:
    conn_str = os.getenv("SQL_CONNECTION")
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    time = datetime.datetime.utcnow()
#GENERATING RANDOM NUMBER FOR SENSORS WITH IN THE RANGE
    for sensor_id in range(1, 21):
        temp = random.randint(5, 18)
        wind = random.randint(12, 24)
        rh = random.randint(30, 60)
        co2 = random.randint(400, 1600)
#SQL DATA STRUCTURE
        sql_values= """
        INSERT INTO SensorReadings ([Sensor ID], [Temperature (in Celsius)], [Wind (miles/hour)], [R.Humidity (%)], [CO2 level (ppm)], [Date and Time])
        VALUES (?, ?, ?, ?, ?, ?)
        """
#RANDOM NUMBERS TRANSFERRED TO SQL DATA STRUCTURE
        values = (sensor_id, temp, wind, rh, co2, time)
        cursor.execute(sql_values,values)
# CONNECTION CLOSED
    conn.commit()
    conn.close()
    return func.HttpResponse(
        "TASK 1 COMPLETED - 20 random sensor readings inserted into the table.",

    )

##### TASK 2 #####



##CONNECTING TO THE SERVER##
@app.route(route="task_2")
def task_2(req: func.HttpRequest) -> func.HttpResponse:
    conn_str = os.getenv("SQL_CONNECTION")
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
## CALCULATING THE MAX, MIN AND AVG WITH QUERY
    query = """
        SELECT 
            [Sensor ID],
            MIN([Temperature (in Celsius) ]),
            MAX([Temperature (in Celsius) ]),
            AVG([Temperature (in Celsius) ]),

            MIN([Wind (miles/hour)]),
            MAX([Wind (miles/hour)]),
            AVG([Wind (miles/hour)]),

            MIN([R.Humidity (%) ]),
            MAX([R.Humidity (%) ]),
            AVG([R.Humidity (%) ]),

            MIN([CO2 level (ppm) ]),
            MAX([CO2 level (ppm) ]),
            AVG([CO2 level (ppm) ])

        FROM SensorReadings
        GROUP BY [Sensor ID]
    """
#EXCECUTING QUERY AND PUTTING IT INTO STATS
    cursor.execute(query)
    stats = cursor.fetchall()
    timestamp = datetime.datetime.utcnow()
# SQL DATA STRUCTURE
    for row in stats:
        cursor.execute("""
            INSERT INTO SensorStats (
                [Sensor ID],
                [Min Temperature (in Celsius)],
                [Max Temperature (in Celsius)],
                [Avg Temperature (in Celsius)],

                [Min Wind (miles/hour)],
                [Max Wind (miles/hour)],
                [Avg Wind (miles/hour)],

                [Min R.Humidity (%)],
                [Max R.Humidity (%)],
                [Avg R.Humidity (%)],
                       
                [Min CO2 level (ppm)],
                [Max CO2 level (ppm)],
                [Avg CO2 level (ppm)],
                       
                [Date and Time]
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
#STATS DATA TRANSFERED TO SQL        
        row[0],  # Sensor ID
        row[1], row[2], float(row[3]),   # Temp min max avg
        row[4], row[5], float(row[6]),   # Wind
        row[7], row[8], float(row[9]),   # Humidity
        row[10], row[11], float(row[12]),# CO2
        timestamp  # Date and Time
        )
#CONNECTION CLOSED
    conn.commit()
    conn.close()
    return func.HttpResponse(
        "TASK 2 COMPLETED - Average of sensors are calculated",
    )


