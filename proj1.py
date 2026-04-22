
from dataclasses import dataclass   
import math
@dataclass(frozen=True)
class GlobeRect:
    lo_lat: int
    hi_lat: int 
    west_long: int
    east_long: int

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

region_conditions = [ RegionCondition(
        region = Region(
            rect = GlobeRect(
                lo_lat=35.5,
                hi_lat=35.9,
                west_long=139.4,
                east_long=140.0
            ),
            name = "Tokyo",
            terrain = "other"
        ),
        year=2024,
        pop=37000000,
        ghg_rate=7.0e7
    ), RegionCondition(
        region= Region(
            rect= GlobeRect(
                lo_lat=6.2,
                hi_lat=6.7,
                west_long=3.0,
                east_long=3.7
            ),
            name="Lagos",
            terrain="other"
        ),
        year= 2024,
        pop= 16500000,
        ghg_rate= 3.0e7
    ),

    RegionCondition(
        region= Region(
            rect= GlobeRect(
                lo_lat=23.0,
                hi_lat=27.5,
                west_long=-92.5,
                east_long=-86.0
            ),
            name="Central Gulf of Mexico",
            terrain="ocean"
        ),
        year=2024,
        pop=0,
        ghg_rate=1.0e8
    ),

    RegionCondition(
        region= Region(
            rect= GlobeRect(
                lo_lat=35.0,
                hi_lat=35.6,
                west_long=-120.9,
                east_long=-120.2
            ),
            name="San Luis Obispo",
            terrain="forest"
        ),
        year=2024,
        pop=150000,
        ghg_rate=1.0e6
    ),
]

def emissions_per_capita(rc: RegionCondition) -> float:
    #Takes a RegionConditon in and outputs the tons of CO2 emitted per person 
    if rc.pop == 0:
        return 0.0
    return rc.ghg_rate/rc.pop
    

def area(gr: GlobeRect) -> float:
    #Takes in a Globerect and outputs the estimated surface area 
    R = 6378.1
    if gr.west_long < 0: 
        lamda1 = (gr.west_long+360)*math.pi/180
    else:
        lamda1 = gr.west_long*math.pi/180
    if gr.east_long < 0: 
        lamda2 = (gr.east_long+360)*math.pi/180
    else:
        lamda2 = gr.east_long*math.pi/180
    
    theta1 = gr.lo_lat*math.pi/180
    theta2 = gr.hi_lat*math.pi/180

    return R*R *abs(lamda2 - lamda1)*abs(math.sin(theta2) - math.sin(theta1)) #1.09 over the expected value, fix that bruh
   

def emissions_per_square_km(rc: RegionCondition) -> float:
    #Takes a RegionConmdition argumnent and outputs the tons of CO₂ equivalent per square kilometer.
    A = area(rc.region.rect)
    if A == 0:
        raise ValueError('Must have an Area greater than 0')
    return rc.ghg_rate/A
    

def densest(rc_list: list[RegionCondition], idx: int = 0, most_dense: RegionCondition = None) -> str:
    #Takes a list of RegionCondition values and returns the name of the region with the highest population density
    r1 = rc_list.copy()

    if most_dense == None:
        r2 = r1[idx]
        return(densest(r1, idx+1, r2))
    
    r2 = most_dense
    
    if idx == len(r1):
        
        return r2.region.name
    
    most_dense_density:float = r2.pop/area(r2.region.rect)
    pop_density:float = r1[idx].pop/area(r1[idx].region.rect)
    
    if pop_density > most_dense_density:
        r2 = r1[idx]
    
    return(densest(r1, idx+1, r2)) #gotta add a divide by zero check in there bruh

def growth(terrain_name: str , Value: int) -> float :
    if terrain_name == 'ocean':
        growth_rate = 0.0001
        return (Value + (Value*growth_rate))
    
    elif terrain_name == 'mountains':
        growth_rate = 0.0005
        return (Value + (Value*growth_rate))
    
    elif terrain_name == 'forest':
        growth_rate = 0.0001
        return (Value + (Value*growth_rate))
    
    elif terrain_name == 'other':
        growth_rate = 0.0002
        return (Value - (Value*growth_rate))

def project_condition(rc: RegionCondition, years:int):
    if years == 0: 
        return rc
    
    r1 = RegionCondition(rc.region, rc.year + 1, int(growth(rc.region.terrain, rc.pop)), growth(rc.region.terrain, rc.ghg_rate))
    return project_condition(r1, years-1)
    


#complete your tasks in this file
