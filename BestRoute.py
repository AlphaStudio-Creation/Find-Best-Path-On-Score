'''

A small tiny stupid model for CHHK MM.

Find best route...

coded by a handsome guy :)))))

'''

# Packages

import numpy as np
from IPython.display import clear_output
import matplotlib.pyplot as plt
import pandas as pd

# Constants/Settings START

INTERACTIVE_SHELL = True
PROFIT_RATE = 0.5
OIL_COST = 12 # PER UNIT
DISTANCE_MODE = "plane" # Using "world" mode in format of (lat,long)
STOPS = {

  "Stop1": {

    "pos": (0,0,0),
    "demand": 1000,
    "capacity": 250

  },

  "Stop2": {

    "pos": (100,10,100),
    "demand": 10,
    "capacity": 150

  },

  "Stop3": {

    "pos": (0,10,5),
    "demand": 300,
    "capacity": 600

  },

  "Stop4": {

    "pos": (40,40,3),
    "demand": 2000,
    "capacity": 1000

  }

}

STARTING_STOP = next(iter(STOPS.keys()))

R = 6371e3 # Earth Radius
BAR_WIDTH = 0.4 # Bar width for graphing

# constants/settins end

# MAIN

Total_Cost = 0
Total_Earning = 0
BestRoute = []

Costs_values = [0]
Earning_values = [0]
Profit_values = [0]

def Get_Best_Profit_Stop(SearchName):

  global Total_Cost
  global Total_Earning

  '''

  Getting shortest stop start from searching stop

  '''

  BestScore = 0
  BestProfit_Stop = None
  SearchStopData = STOPS[SearchName]
  FinalCost = 0
  FinalEarning = 0
  FinalProfit = 0

  for StopName,StopData in STOPS.items():

    if StopName == SearchName or StopName in BestRoute:

      continue

    SearchStopPos = SearchStopData["pos"]
    StopPos = StopData["pos"]

    if DISTANCE_MODE == "world":

      '''
      Haversine formula
      '''

      phi1 = SearchStopPos[0] * np.pi / 180 # convert to radian
      phi2 = StopPos[0] * np.pi / 180

      dphi = (SearchStopPos[0] - StopPos[0]) * np.pi / 180
      dlambda = (SearchStopPos[1] - StopPos[1]) * np.pi / 180

      a = np.sin(dphi/2) * np.sin(dphi/2) + np.cos(phi1) * np.cos(phi2) * np.sin(dlambda/2) * np.sin(dlambda/2)

      c = 2 * np.atan2(np.sqrt(a),np.sqrt(1-a))

      X_Dis = R * c # to meters

      height = SearchStopPos[2] - StopPos[2]

      Dis = np.sqrt( (X_Dis) ** 2 + (height) ** 2 )

    else:

      Dis = np.sqrt( ((SearchStopPos[0] - StopPos[0]) ** 2 + (SearchStopPos[1] - StopPos[1]) ** 2) + (SearchStopPos[2] - StopPos[2]) ** 2 )

    Earning = Dis * StopData["demand"] * PROFIT_RATE
    Cost = Dis * OIL_COST

    Profit = Earning - Cost

    Score = ((Profit - (OIL_COST * Dis) ) / StopData["demand"]) * ((StopData["capacity"] - StopData["demand"]) / StopData["capacity"])

    if Score > BestScore:

      BestProfit_Stop = StopName
      BestScore = Score
      FinalCost = Cost
      FinalEarning = Earning
      FinalProfit = Profit

  Total_Cost += FinalCost
  Total_Earning += FinalEarning

  # add data to graphing arrays

  if BestProfit_Stop != None:

    Costs_values.append(FinalCost)
    Earning_values.append(FinalEarning)
    Profit_values.append(FinalProfit)

  return BestProfit_Stop


def Find_Best_Route(SearchingStop):

  '''
  Recursive looping
  '''

  if len(BestRoute) == len(STOPS):

    return

  BestProfit_Stop = Get_Best_Profit_Stop(SearchingStop)

  if BestProfit_Stop == None:

    return

  BestRoute.append(BestProfit_Stop)

  Find_Best_Route(BestProfit_Stop)

def Evaluate_Route(StartingStop):

  '''
  Main calling function :))
  '''

  BestRoute.append(StartingStop)
  Find_Best_Route(StartingStop)

if INTERACTIVE_SHELL == True:

  STOPS = {}

  while True:

    input_name = input("Enter station name (enter exit to continue): ")

    if input_name == "exit":

      break

    input_position_x = float(input("Enter station position x/lat: "))
    input_position_y = float(input("Enter station position y/long: "))
    input_position_z = float(input("Enter station position z/height: "))
    input_demand = int(input("Enter station demand: "))
    input_capacity = int(input("Enter station capacity: "))

    STOPS[input_name] = {
        
      "pos": (input_position_x,input_position_y,input_position_z),
      "demand": input_demand,
      "capacity": input_capacity

    }

    clear_output(wait=False)

    print("CURRENT SAVED STOPS: ",STOPS)

  clear_output(wait=False)

  STARTING_STOP = input("Enter starting station (blank to keep default): ")

  if STARTING_STOP == "":
    STARTING_STOP = next(iter(STOPS.keys()))

  clear_output(wait=False)

  DISTANCE_MODE = input("Enter distance mode (blank to keep plane mode): ")

  if DISTANCE_MODE == "":

    DISTANCE_MODE = "plane"

  clear_output(wait=False)

Evaluate_Route(STARTING_STOP)

print("---------------------------------------------------------------------")

print("BEST ROUTE:")

for i in range(len(BestRoute)):

  print(f"{i+1}. {BestRoute[i]} ->")

print("---------------------------------------------------------------------")

print(f"Total Cost: {Total_Cost}")

print("---------------------------------------------------------------------")

print(f"Total Earning: {Total_Earning}")

print("---------------------------------------------------------------------")

print(f"Total Profit: {Total_Earning - Total_Cost}")

print("---------------------------------------------------------------------")

#GRAPH

print("BAR CHART:")

df = pd.DataFrame({"Stations": BestRoute,"Earnings": Earning_values,"Costs": Costs_values,"Profits": Profit_values})

df.plot(x="Stations",y=["Earnings","Costs","Profits"],kind="bar",width=BAR_WIDTH)

plt.ylabel("Values")
plt.show()

print("---------------------------------------------------------------------")

print("LINE GRAPH:")

df.plot(x="Stations",y=["Profits"],kind="line",marker=".",markersize=12,markerfacecolor="red")

plt.xticks(range(len(df)), df["Stations"], rotation=45)
plt.ylabel("Values")
plt.show()