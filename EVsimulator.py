m = 1500      # kg
g = 9.81      # m/s^2
rho = 1.2     # kg/m^3
Cd = 0.30
A = 2.2       # m^2
Crr = 0.012
def road_load_power(v,a):
    f_aero=0.5*rho*Cd*A*v**2
    f_roll=Crr*m*g
    f_iner=m*a 
    if(v>0.1):
        F=f_aero+f_roll+f_iner
    else:
        F=f_aero+f_iner
    power=F*v 
    return power

speeds=[]
f=open('udds.txt')
for line in f:
    parts=line.split()
    if len(parts)==2:
        try:
            speeds.append(float(parts[1])*0.44704)
        except ValueError:
            pass
f.close()
energy_out = 0
energy_regen = 0
distance = 0
regen_efficiency = 0.6
drive_efficiency = 0.9
battery_kwh= 40
for i in range(1,len(speeds)):
    previous=speeds[i-1]
    current=speeds[i]
    dt=1
    a= (current-previous)/dt
    v=(current+previous)/2
    p= road_load_power(v,a)
    if p>0:
        energy_out += p*dt/drive_efficiency
    else:
        energy_regen += p*dt * regen_efficiency*drive_efficiency
    distance += v*dt
    energy_net = (energy_out + energy_regen)/3600
    soc=(battery_kwh*1000-energy_net)/(battery_kwh*1000)*100


km_per_wh=(distance/1000)/(energy_net)
range_km=km_per_wh*battery_kwh*1000
