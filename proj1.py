import sys
import unittest
import math
from typing import *
from dataclasses import dataclass

sys.setrecursionlimit(10**6)

## Task 1:

@dataclass(frozen=True)
class GlobeRect:
    lo_lat: float
    hi_lat: float
    west_long: float
    east_long: float

@dataclass(frozen=True)
class Region:
    rect: GlobeRect
    name: str
    terrain: str

@dataclass(frozen=True)
class RegionCondition:
    region: Region
    year: int
    pop: int
    ghg_rate: float


## Task 2:

london = RegionCondition(Region(GlobeRect(51.3, 51.5, -0.1, -0.07), "London", "other"), 2024, 9841000, 373000000)

newyork = RegionCondition(Region(GlobeRect(40.5, 40.9, -74.2, -73.7), "New York", "other"), 2019, 8336817, 92000000)

pacific = RegionCondition(Region(GlobeRect(10, 30, -160.0, -120.0), "Pacific Ocean", "ocean"), 2025, 0, 38100000000)

sanluisobispo = RegionCondition(Region(GlobeRect(35.2, 35.3, -120.7, -120.6), "San Luis Obispo", "other"), 2019, 47408, 339290)

region_conditions = [london, newyork, pacific, sanluisobispo]


## Task 3:

def emissions_per_capita(rc: RegionCondition) -> float:
    # returns yearly emissions per person
    if rc.pop == 0:
        return 0.0
    return rc.ghg_rate/rc.pop

def area(gr: GlobeRect) -> float:
    # returns surface area of the region in square kilometers
    r = 6378.1

    west = math.radians(gr.west_long)
    east = math.radians(gr.east_long)
    low = math.radians(gr.lo_lat)
    high = math.radians(gr.hi_lat)

    difference = east - west
    if difference < 0:
        difference = difference + 2 * math.pi

    return (r ** 2) * abs(difference) * abs(math.sin(high) - math.sin(low))

def emissions_per_square_km(rc: RegionCondition) -> float:
    # returns tons of emissions per square kilometer
    rcarea = area(rc.region.rect)
    if rcarea == 0:
        return 0.0
    return rc.ghg_rate/rcarea

def density(rc: RegionCondition) -> float:
    # returns population density
    rcarea = area(rc.region.rect)
    if rcarea == 0:
        return 0.0
    return rc.pop / rcarea

def densest_helper(rc_list: list[RegionCondition], index: int) -> RegionCondition:
    # helper function
    if index == len(rc_list) - 1:
        return rc_list[index]
    best = densest_helper(rc_list, index + 1)
    if density(rc_list[index]) >= density(best):
        return rc_list[index]
    else:
        return best

def densest(rc_list: list[RegionCondition]) -> str:
    # returns region with highest population density
    if rc_list == []:
        raise ValueError("list empty")
    return densest_helper(rc_list, 0).region.name


## Task 4:

def g_rate(terrain: str) -> float:
    # returns the scaling
    if terrain == "ocean":
        return 0.0001
    elif terrain == "mountains":
        return 0.0005
    elif terrain == "forest":
        return -0.00001
    else:
        return 0.0003


def populationgrowth(pop: int, rate: float, years: int) -> int:
    # returns population growth
    if years == 0:
        return pop
    new_p = int(pop * (1 + rate))
    return populationgrowth(new_p, rate, years - 1)


def project_condition(rc: RegionCondition, years: int) -> RegionCondition:
    # returns new RegionCondition projected forward by a number of years.
    if years < 0:
        raise ValueError("negative")
    rate = g_rate(rc.region.terrain)
    new_p = populationgrowth(rc.pop, rate, years)
    if rc.pop == 0:
        new_g = 0.0
    else:
        new_g = rc.ghg_rate * (new_p / rc.pop)
    return RegionCondition(rc.region, rc.year + years, new_p, new_g)