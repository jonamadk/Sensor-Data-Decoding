""" os, glob, and csv :Module to load sensor data from CSV files in the datasets directory.

"""

import os
import glob
import csv


def load_sensor_data():
    """
    Load Sensor data

    Returns:
        list: list of sensor data
    """

    sensor_data = []
    sensor_files = glob.glob(os.path.join(os.getcwd(), "datasets", "*.csv"))
    for datafile in sensor_files:
        with open(file=datafile, encoding="utf-8") as data_file:
            data_reader = csv.DictReader(data_file, delimiter=',')
            for row in data_reader:
                sensor_data.append(row)
    return sensor_data

result = load_sensor_data()
print(result)